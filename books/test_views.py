from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum
from django.contrib.auth import get_user_model
from .models import Book, BookCategory, BookReview, BookFavorite, UserBehavior, Order, OrderItem, Cart

User = get_user_model()


@login_required
def test_models(request):
    """测试所有模型是否正常工作"""
    try:
        # 统计数据
        category_count = BookCategory.objects.count()
        book_count = Book.objects.count()
        user_count = User.objects.count()
        cart_count = Cart.objects.count()
        order_count = Order.objects.count()
        review_count = BookReview.objects.count()
        favorite_count = BookFavorite.objects.count()
        behavior_count = UserBehavior.objects.count()

        # 订单总营收
        total_revenue = Order.objects.filter(status='已完成').aggregate(
            Sum('total_price')
        )['total_price__sum'] or 0

        # 获取一些示例数据
        categories = list(BookCategory.objects.values('id', 'name', 'icon')[:5])
        books = list(Book.objects.values('id', 'name', 'price', 'stock', 'sales_count')[:5])

        return JsonResponse({
            'status': 'success',
            'data': {
                'categories': {
                    'count': category_count,
                    'samples': categories
                },
                'books': {
                    'count': book_count,
                    'samples': books
                },
                'users': user_count,
                'cart_items': cart_count,
                'orders': order_count,
                'total_revenue': float(total_revenue),
                'reviews': review_count,
                'favorites': favorite_count,
                'behaviors': behavior_count,
                'message': f'✅ 所有模型测试通过！共有 {book_count} 本书，{user_count} 个用户，{order_count} 个订单'
            }
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': str(e)
        }, status=500)


@login_required
def test_recommend(request):
    """测试推荐系统"""
    try:
        from .recommend import RecommendEngine

        # 获取推荐
        recommended_books = RecommendEngine.get_personalized_recommendations(
            request.user, limit=10
        )

        # 获取热门推荐
        hot_books = RecommendEngine.get_hot_recommendations(limit=5)

        # 获取用户行为统计
        behavior_count = UserBehavior.objects.filter(user=request.user).count()

        return JsonResponse({
            'status': 'success',
            'data': {
                'personalized': [
                    {
                        'id': book.id,
                        'name': book.name,
                        'price': float(book.price),
                        'real_price': book.real_price(),
                        'stock': book.stock,
                        'sales_count': book.sales_count,
                        'category': book.category.name,
                    }
                    for book in recommended_books[:5]
                ],
                'hot': [
                    {
                        'id': book.id,
                        'name': book.name,
                        'price': float(book.price),
                        'sales_count': book.sales_count,
                    }
                    for book in hot_books
                ],
                'user_behaviors': behavior_count,
                'message': f'✅ 推荐系统工作正常！已生成 {len(recommended_books)} 条个性化推荐'
            }
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': str(e)
        }, status=500)


@login_required
def test_record_behavior(request):
    """测试记录用户行为"""
    try:
        from .recommend import RecommendEngine

        book = Book.objects.first()
        if not book:
            return JsonResponse({
                'status': 'error',
                'message': '没有找到书籍，请先生成测试数据'
            }, status=404)

        RecommendEngine.record_behavior(
            request.user,
            book,
            'click',
            request
        )

        # 获取行为记录总数
        behavior_count = UserBehavior.objects.filter(user=request.user).count()

        return JsonResponse({
            'status': 'success',
            'message': f'✅ 已记录用户行为: 点击了 "{book.name}"',
            'data': {
                'book': book.name,
                'behavior_type': 'click',
                'total_behaviors': behavior_count
            }
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': str(e)
        }, status=500)


@login_required
def test_stats(request):
    """测试统计功能"""
    try:
        from .stats import StatisticsService

        order_stats = StatisticsService.get_order_stats()
        book_sales = StatisticsService.get_book_sales_stats()
        user_stats = StatisticsService.get_user_stats()
        review_stats = StatisticsService.get_review_stats()
        inventory_stats = StatisticsService.get_inventory_stats()
        weekly_stats = StatisticsService.get_weekly_stats()

        # QuerySet 不能直接 JSON 序列化，转为 list
        order_stats['status_stats'] = list(order_stats['status_stats'])
        book_sales['best_sellers'] = list(book_sales['best_sellers'])
        book_sales['category_stats'] = list(book_sales['category_stats'])
        review_stats['rating_distribution'] = list(review_stats['rating_distribution'])

        return JsonResponse({
            'status': 'success',
            'data': {
                'orders': order_stats,
                'sales': book_sales,
                'users': user_stats,
                'reviews': review_stats,
                'inventory': inventory_stats,
                'weekly_trend': weekly_stats,
                'message': '✅ 统计功能工作正常！'
            }
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': str(e)
        }, status=500)