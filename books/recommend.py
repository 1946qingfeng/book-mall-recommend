from django.db.models import Count, Q, Sum, F, FloatField, Value, Case, When, IntegerField
from django.db.models.functions import Coalesce, Cast
from .models import Book, UserBehavior, BookFavorite, OrderItem, BookReview, BookCategory
from collections import defaultdict
from django.utils import timezone
from datetime import timedelta
import random
import math
import jieba


class RecommendEngine:
    """智能推荐引擎 - 增强版"""

    @staticmethod
    def get_personalized_recommendations(user, limit=12):
        """获取个性化推荐 - 混合算法"""
        if not user or not user.is_authenticated:
            return RecommendEngine.get_hot_recommendations(limit)

        # 获取用户偏好
        user_preferences = RecommendEngine._get_user_preferences(user)

        # 如果没有行为数据，返回热门推荐
        if not user_preferences['categories'] and not user_preferences['authors']:
            return RecommendEngine.get_hot_recommendations(limit)

        # 1. 协同过滤 (40% 权重)
        cf_books = RecommendEngine._collaborative_filtering(user)

        # 2. 基于内容的推荐 (30% 权重)
        content_books = RecommendEngine._content_based_recommendations(user, user_preferences)

        # 3. 行为偏好推荐 (20% 权重)
        behavior_books = RecommendEngine._behavior_based_recommendations(user)

        # 4. 热门补全 (10% 权重)
        hot_books = RecommendEngine.get_hot_recommendations(10)

        # 合并推荐结果
        recommendations = {}

        # 协同过滤
        for book, score in cf_books[:8]:
            recommendations[book.id] = recommendations.get(book.id, 0) + score * 0.4

        # 内容推荐
        for book, score in content_books[:10]:
            recommendations[book.id] = recommendations.get(book.id, 0) + score * 0.3

        # 行为推荐
        for book, score in behavior_books[:8]:
            recommendations[book.id] = recommendations.get(book.id, 0) + score * 0.2

        # 热门推荐
        for book in hot_books[:5]:
            recommendations[book.id] = recommendations.get(book.id, 0) + 0.1

        # 获取已购买的书籍ID
        purchased_ids = OrderItem.objects.filter(
            order__user=user,
            order__status__in=['已完成', '待发货']
        ).values_list('book_id', flat=True).distinct()

        # 过滤已购买的书籍
        recommended_books = Book.objects.filter(
            id__in=recommendations.keys(),
            is_active=True
        ).exclude(id__in=purchased_ids)

        # 按推荐分数排序
        recommended_books = sorted(
            recommended_books,
            key=lambda b: recommendations.get(b.id, 0),
            reverse=True
        )

        return recommended_books[:limit]

    @staticmethod
    def _get_user_preferences(user):
        """获取用户偏好"""
        # 获取用户购买和收藏的书籍
        purchased_books = Book.objects.filter(
            orderitem__order__user=user,
            orderitem__order__status__in=['已完成', '待发货']
        ).distinct()

        favorite_books = Book.objects.filter(
            bookfavorite__user=user
        ).distinct()

        all_books = purchased_books | favorite_books

        # 统计分类偏好
        category_pref = {}
        author_pref = {}

        for book in all_books:
            category_pref[book.category_id] = category_pref.get(book.category_id, 0) + 1
            if book.author:
                author_pref[book.author] = author_pref.get(book.author, 0) + 1

        # 排序
        categories = sorted(category_pref.items(), key=lambda x: x[1], reverse=True)[:3]
        authors = sorted(author_pref.items(), key=lambda x: x[1], reverse=True)[:3]

        return {
            'categories': [c[0] for c in categories],
            'authors': [a[0] for a in authors],
        }

    @staticmethod
    def _collaborative_filtering(user):
        """协同过滤 - 找到相似用户"""
        # 获取用户购买的书籍
        user_books = set(
            OrderItem.objects.filter(
                order__user=user,
                order__status__in=['已完成', '待发货']
            ).values_list('book_id', flat=True)
        )

        if not user_books:
            return []

        # 找到相似用户（购买了相同书籍的用户）
        similar_users = OrderItem.objects.filter(
            book_id__in=user_books,
            order__status__in=['已完成', '待发货']
        ).exclude(
            order__user=user
        ).values('order__user').annotate(
            common_count=Count('book_id', distinct=True)
        ).order_by('-common_count')[:20]

        # 获取相似用户购买的书籍
        similar_user_ids = [u['order__user'] for u in similar_users]
        recommendations = defaultdict(float)

        for similar_user_id in similar_user_ids[:10]:
            books = OrderItem.objects.filter(
                order__user_id=similar_user_id,
                order__status__in=['已完成', '待发货']
            ).exclude(
                book_id__in=user_books
            ).values('book_id').annotate(
                count=Count('id')
            )

            for book in books:
                recommendations[book['book_id']] += book['count'] * 0.5

        # 获取书籍对象
        recommended_books = Book.objects.filter(
            id__in=recommendations.keys(),
            is_active=True
        )

        return [(book, recommendations[book.id]) for book in
                sorted(recommended_books, key=lambda b: recommendations[b.id], reverse=True)]

    @staticmethod
    def _content_based_recommendations(user, preferences):
        """基于内容的推荐"""
        # 获取用户喜欢的分类
        favorite_category_ids = preferences.get('categories', [])
        favorite_authors = preferences.get('authors', [])

        if not favorite_category_ids:
            return []

        # 获取用户已购买的书籍
        purchased_ids = OrderItem.objects.filter(
            order__user=user,
            order__status__in=['已完成', '待发货']
        ).values_list('book_id', flat=True)

        # 推荐同分类的书籍
        query = Q(category_id__in=favorite_category_ids)
        if favorite_authors:
            query |= Q(author__in=favorite_authors)

        recommendations = Book.objects.filter(
            query,
            is_active=True
        ).exclude(
            id__in=purchased_ids
        ).annotate(
            review_cnt=Count('reviews'),
            score=Cast(
                F('sales_count') * 0.5 +
                F('click_count') * 0.3 +
                F('review_cnt') * 0.2,
                FloatField()
            )
        ).order_by('-score')[:20]

        return [(book, 1.0 / (i + 1)) for i, book in enumerate(recommendations)]

    @staticmethod
    def _behavior_based_recommendations(user):
        """基于行为偏好的推荐"""
        # 获取用户最近的行为
        recent_behaviors = UserBehavior.objects.filter(
            user=user
        ).order_by('-create_time')[:100]

        if not recent_behaviors:
            return []

        # 行为权重
        behavior_weights = {
            'purchase': 5,
            'favorite': 4,
            'add_cart': 3,
            'review': 2,
            'click': 1,
            'view': 0.5,
        }

        # 计算书籍得分
        scores = defaultdict(float)
        for behavior in recent_behaviors:
            weight = behavior_weights.get(behavior.behavior_type, 1)
            # 时间衰减
            days_ago = (timezone.now() - behavior.create_time).days
            time_decay = max(0.3, 1 - days_ago * 0.03)
            scores[behavior.book_id] += weight * time_decay

        # 获取书籍
        recommended_books = Book.objects.filter(
            id__in=scores.keys(),
            is_active=True
        )

        return [(book, scores[book.id]) for book in
                sorted(recommended_books, key=lambda b: scores[b.id], reverse=True)]

    @staticmethod
    def get_hot_recommendations(limit=12):
        """热门推荐 - 基于销量和点击"""
        return list(Book.objects.filter(
            is_active=True
        ).annotate(
            review_cnt=Count('reviews'),
            hot_score=Cast(
                F('sales_count') * 2 +
                F('click_count') * 0.5 +
                F('review_cnt') * 0.5,
                FloatField()
            )
        ).order_by('-hot_score')[:limit])

    @staticmethod
    def get_related_books(book, limit=8):
        """获取相关书籍推荐"""
        # 计算相关性
        related = Book.objects.filter(
            Q(category=book.category) |
            Q(author=book.author) |
            Q(publisher=book.publisher),
            is_active=True
        ).exclude(
            id=book.id
        ).annotate(
            relevance=Case(
                When(Q(category=book.category), then=Value(3)),
                When(Q(author=book.author), then=Value(2)),
                When(Q(publisher=book.publisher), then=Value(1)),
                default=Value(0),
                output_field=FloatField()
            )
        ).order_by('-relevance', '-sales_count')[:limit]

        return list(related)

    @staticmethod
    def record_behavior(user, book, behavior_type, request=None):
        """记录用户行为"""
        if not user or not user.is_authenticated:
            return

        try:
            UserBehavior.objects.create(
                user=user,
                book=book,
                behavior_type=behavior_type,
                session_id=request.session.session_key if request else None,
                ip_address=request.META.get('REMOTE_ADDR') if request else None
            )

            # 更新书籍统计
            if behavior_type in ('click', 'view'):
                Book.objects.filter(id=book.id).update(click_count=F('click_count') + 1)
            elif behavior_type == 'purchase':
                book.sales_count = F('sales_count') + 1
                book.save(update_fields=['sales_count'])

        except Exception as e:
            print(f"记录行为失败: {e}")

    @staticmethod
    def get_smart_search(keyword):
        """智能搜索 - 支持分词和模糊匹配"""
        if not keyword:
            return Book.objects.filter(is_active=True).order_by('-sales_count')

        # 使用 jieba 分词
        words = jieba.cut(keyword)
        words = [w for w in words if len(w) > 1]

        # 构建搜索条件
        query = Q(name__icontains=keyword) | Q(author__icontains=keyword)

        # 分词搜索
        for word in words:
            query |= Q(name__icontains=word) | Q(author__icontains=word)

        # 构建 When 条件列表
        when_list = []

        # 完全匹配优先级最高
        when_list.append(When(Q(name__iexact=keyword), then=Value(100)))
        when_list.append(When(Q(author__iexact=keyword), then=Value(90)))

        # 包含关键词
        when_list.append(When(Q(name__icontains=keyword), then=Value(50)))
        when_list.append(When(Q(author__icontains=keyword), then=Value(40)))

        # 分词匹配
        if words:
            when_list.append(When(Q(name__icontains=words[0]), then=Value(30)))
            if len(words) > 1:
                when_list.append(When(Q(name__icontains=words[1]), then=Value(20)))

        # 默认值
        when_list.append(When(~Q(name__icontains=keyword), then=Value(1)))

        # 使用 Case 和 When
        results = Book.objects.filter(query, is_active=True).annotate(
            relevance=Case(
                *when_list,
                default=Value(1),
                output_field=IntegerField()
            )
        ).order_by('-relevance', '-sales_count')

        return results

    @staticmethod
    def get_search_suggestions(keyword, limit=10):
        """搜索建议"""
        if not keyword or len(keyword) < 2:
            return []

        # 从书籍名称和作者中获取建议
        books = Book.objects.filter(
            Q(name__icontains=keyword) | Q(author__icontains=keyword),
            is_active=True
        ).values('name', 'author').distinct()[:limit]

        suggestions = []
        for book in books:
            if keyword.lower() in book['name'].lower():
                suggestions.append(book['name'])
            elif book['author'] and keyword.lower() in book['author'].lower():
                suggestions.append(f"作者: {book['author']}")

        return suggestions[:limit]