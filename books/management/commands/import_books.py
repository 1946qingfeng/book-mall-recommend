import csv
import json
import os
from django.core.management.base import BaseCommand
from django.core.files import File
from django.conf import settings
from books.models import Book, BookCategory
import requests
from urllib.parse import urlparse
import tempfile


class Command(BaseCommand):
    help = '批量导入书籍数据'

    def add_arguments(self, parser):
        parser.add_argument('file_path', type=str, help='CSV文件路径')
        parser.add_argument('--dry-run', action='store_true', help='模拟运行，不实际导入')

    def handle(self, *args, **options):
        file_path = options['file_path']
        dry_run = options.get('dry_run', False)

        if not os.path.exists(file_path):
            self.stdout.write(self.style.ERROR(f'文件不存在: {file_path}'))
            return

        with open(file_path, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            total = 0
            success = 0
            failed = 0
            failed_rows = []

            for row in reader:
                total += 1
                try:
                    # 获取或创建分类
                    category_name = row.get('category', '未分类')
                    category, _ = BookCategory.objects.get_or_create(name=category_name)

                    # 创建书籍
                    book_data = {
                        'name': row.get('name', '').strip(),
                        'category': category,
                        'price': float(row.get('price', 0)),
                        'stock': int(row.get('stock', 0)),
                        'discount': float(row.get('discount', 1.0)),
                        'author': row.get('author', ''),
                        'publisher': row.get('publisher', ''),
                        'description': row.get('description', ''),
                        'isbn': row.get('isbn', ''),
                        'pages': int(row.get('pages', 0)) if row.get('pages') else None,
                        'warning_stock': int(row.get('warning_stock', 10)),
                    }

                    # 处理原价
                    if row.get('original_price'):
                        book_data['original_price'] = float(row.get('original_price'))

                    if dry_run:
                        self.stdout.write(f'[DRY RUN] 将导入: {book_data["name"]}')
                        success += 1
                        continue

                    book = Book.objects.create(**book_data)

                    # 处理封面图片
                    if row.get('cover_url'):
                        self._download_cover(book, row['cover_url'])

                    success += 1
                    self.stdout.write(f'成功导入: {book.name}')

                except Exception as e:
                    failed += 1
                    failed_rows.append((total, row.get('name', '未知'), str(e)))
                    self.stdout.write(self.style.ERROR(f'导入失败 (行{total}): {e}'))

            # 输出统计
            self.stdout.write(self.style.SUCCESS(f'\n导入完成!'))
            self.stdout.write(f'总计: {total} 条')
            self.stdout.write(f'成功: {success} 条')
            self.stdout.write(f'失败: {failed} 条')

            if failed_rows:
                self.stdout.write(self.style.WARNING('\n失败详情:'))
                for idx, name, error in failed_rows[:10]:
                    self.stdout.write(f'  行{idx}: {name} - {error}')

    def _download_cover(self, book, url):
        """下载封面图片"""
        try:
            response = requests.get(url, timeout=30)
            if response.status_code == 200:
                # 获取文件扩展名
                parsed = urlparse(url)
                ext = os.path.splitext(parsed.path)[1] or '.jpg'

                # 保存到临时文件
                with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:
                    tmp.write(response.content)
                    tmp.flush()
                    book.cover.save(f'{book.id}{ext}', File(open(tmp.name, 'rb')))
                    os.unlink(tmp.name)
                    book.save()
        except Exception as e:
            self.stdout.write(self.style.WARNING(f'下载封面失败 {book.name}: {e}'))