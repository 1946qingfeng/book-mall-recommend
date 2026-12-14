from django.db.models import Count, Sum, Avg, Q, F
from django.utils import timezone
from datetime import datetime, timedelta
from .models import Book, Order, OrderItem, User, BookReview, BookCategory


class StatisticsService:

    @staticmethod
    def get_order_stats(start_date=None, end_date=None):
        """订单统计"""
        queryset = Order.objects.all()
        if start_date:
            queryset = queryset.filter(create_time__gte=start_date)
        if end_date:
            queryset = queryset.filter(create_time__lte=end_date)

        total_orders = queryset.count()
        total_revenue = queryset.filter(status='已完成').aggregate(Sum('total_price'))['total_price__sum'] or 0

        # 订单状态统计
        status_stats = queryset.values('status').annotate(
            count=Count('id')
        ).order_by('status')

        return {
            'total_orders': total_orders,
            'total_revenue': float(total_revenue),
            'status_stats': status_stats,
            'today_orders': queryset.filter(create_time__date=timezone.now().date()).count(),
            'pending_orders': queryset.filter(status='待发货').count(),
        }

    @staticmethod
    def get_book_sales_stats(days=30):
        """书籍销售统计"""
        start_date = timezone.now() - timedelta(days=days)

        # 畅销书排行
        best_sellers = OrderItem.objects.filter(
            order__create_time__gte=start_date,
            order__status__in=['已完成', '待发货']
        ).values(
            'book_name', 'book_id'
        ).annotate(
            total_sales=Sum('num'),
            total_revenue=Sum('price'),
        ).order_by('-total_sales')[:10]

        # 分类销售统计
        category_stats = BookCategory.objects.annotate(
            sales_count=Sum('book__orderitem__num', filter=Q(
                book__orderitem__order__create_time__gte=start_date,
                book__orderitem__order__status__in=['已完成', '待发货']
            ))
        ).values('name', 'sales_count').order_by('-sales_count')

        return {
            'best_sellers': best_sellers,
            'category_stats': category_stats,
            'total_sales': OrderItem.objects.filter(
                order__create_time__gte=start_date,
                order__status__in=['已完成', '待发货']
            ).aggregate(Sum('num'))['num__sum'] or 0,
        }

    @staticmethod
    def get_user_stats():
        """用户统计"""
        total_users = User.objects.count()
        today_new = User.objects.filter(date_joined__date=timezone.now().date()).count()
        month_new = User.objects.filter(date_joined__gte=timezone.now() - timedelta(days=30)).count()

        # 活跃用户
        month_active = Order.objects.filter(
            create_time__gte=timezone.now() - timedelta(days=30)
        ).values('user').distinct().count()

        return {
            'total_users': total_users,
            'today_new': today_new,
            'month_new': month_new,
            'month_active': month_active,
        }

    @staticmethod
    def get_review_stats():
        """评价统计"""
        total_reviews = BookReview.objects.count()
        avg_rating = BookReview.objects.aggregate(Avg('rating'))['rating__avg'] or 0

        # 评分分布
        rating_distribution = BookReview.objects.values('rating').annotate(
            count=Count('id')
        ).order_by('rating')

        return {
            'total_reviews': total_reviews,
            'avg_rating': round(avg_rating, 1),
            'rating_distribution': rating_distribution,
        }

    @staticmethod
    def get_inventory_stats():
        """库存统计"""
        total_books = Book.objects.count()
        low_stock_books = Book.objects.filter(stock__lte=F('warning_stock'), stock__gt=0).count()
        out_of_stock_books = Book.objects.filter(stock=0).count()
        normal_stock_books = total_books - low_stock_books - out_of_stock_books

        # 库存分布
        stock_ranges = [
            Book.objects.filter(stock=0).count(),
            Book.objects.filter(stock__gt=0, stock__lte=10).count(),
            Book.objects.filter(stock__gt=10, stock__lte=50).count(),
            Book.objects.filter(stock__gt=50, stock__lte=100).count(),
            Book.objects.filter(stock__gt=100).count(),
        ]

        return {
            'total_books': total_books,
            'low_stock_books': low_stock_books,
            'out_of_stock_books': out_of_stock_books,
            'normal_stock_books': normal_stock_books,
            'stock_ranges': stock_ranges,
        }

    @staticmethod
    def get_weekly_stats():
        """周统计趋势"""
        stats = []
        for i in range(7, 0, -1):
            date = timezone.now().date() - timedelta(days=i)
            day_orders = Order.objects.filter(create_time__date=date).count()
            day_revenue = Order.objects.filter(
                create_time__date=date,
                status='已完成'
            ).aggregate(Sum('total_price'))['total_price__sum'] or 0
            day_users = User.objects.filter(date_joined__date=date).count()

            stats.append({
                'date': date.strftime('%Y-%m-%d'),
                'orders': day_orders,
                'revenue': float(day_revenue),
                'new_users': day_users,
            })

        return stats