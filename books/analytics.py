from django.db.models import Count, Sum, Avg, Q, F
from django.utils import timezone
from datetime import timedelta
from .models import Book, Order, OrderItem, User, UserBehavior, BookReview, BookCategory


class AnalyticsService:
    """数据分析服务"""

    @staticmethod
    def get_user_behavior_patterns(user, days=30):
        """获取用户行为模式"""
        start_date = timezone.now() - timedelta(days=days)

        behaviors = UserBehavior.objects.filter(
            user=user,
            create_time__gte=start_date
        )

        # 行为统计
        behavior_stats = behaviors.values('behavior_type').annotate(
            count=Count('id')
        )

        # 最常浏览的分类
        category_views = behaviors.filter(
            behavior_type='view'
        ).values('book__category__name').annotate(
            count=Count('id')
        ).order_by('-count')[:5]

        # 活跃时段分析
        hourly_activity = behaviors.extra(
            select={'hour': "HOUR(create_time)"}
        ).values('hour').annotate(
            count=Count('id')
        ).order_by('-count')[:3]

        return {
            'behavior_stats': behavior_stats,
            'top_categories': category_views,
            'active_hours': hourly_activity,
            'total_actions': behaviors.count(),
        }

    @staticmethod
    def get_category_insights():
        """分类洞察"""
        categories = BookCategory.objects.annotate(
            book_count=Count('book'),
            total_sales=Sum('book__sales_count'),
            avg_price=Avg('book__price'),
            avg_rating=Avg('book__reviews__rating'),
            review_count=Count('book__reviews'),
        ).order_by('-total_sales')

        return categories

    @staticmethod
    def get_user_segments():
        """用户分群"""
        users = User.objects.all()

        segments = {
            'new_users': users.filter(date_joined__gte=timezone.now() - timedelta(days=30)).count(),
            'active_users': users.filter(
                order__create_time__gte=timezone.now() - timedelta(days=30)
            ).distinct().count(),
            'high_value_users': users.filter(
                order__total_price__gte=500
            ).distinct().count(),
            'returning_users': users.filter(
                order__create_time__gte=timezone.now() - timedelta(days=90),
                order__create_time__lt=timezone.now() - timedelta(days=30)
            ).distinct().count(),
        }

        return segments

    @staticmethod
    def get_recommendation_performance():
        """推荐效果分析"""
        # 统计推荐的点击率和转化率
        behavior_stats = UserBehavior.objects.filter(
            behavior_type__in=['click', 'purchase']
        ).values('behavior_type').annotate(
            count=Count('id')
        )

        return {
            'clicks': behavior_stats.filter(behavior_type='click').first(),
            'purchases': behavior_stats.filter(behavior_type='purchase').first(),
        }