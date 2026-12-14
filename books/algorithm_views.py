from django.http import JsonResponse
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q, F, Sum, Avg, FloatField, Value
from django.db.models.functions import Coalesce
from django.utils import timezone
from collections import defaultdict
import json
import math
from .models import Book, User, UserBehavior, OrderItem, BookFavorite, BookCategory


@login_required
def algorithm_showcase(request):
    """算法展示主页面"""
    return render(request, "books/algorithm_showcase.html")


@login_required
def algorithm_collaborative_filtering(request):
    """协同过滤算法演示"""
    user_id = request.GET.get('user_id')
    if not user_id:
        return JsonResponse({'error': '请提供用户ID'}, status=400)
    try:
        user_id = int(user_id)
    except (TypeError, ValueError):
        return JsonResponse({'error': '用户ID必须是整数'}, status=400)

    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return JsonResponse({'error': '用户不存在'}, status=404)

    # 1. 获取用户购买的书籍
    user_books = set(
        OrderItem.objects.filter(
            order__user=user,
            order__status__in=['已完成', '待发货']
        ).values_list('book_id', flat=True)
    )

    if not user_books:
        return JsonResponse({
            'error': '该用户没有购买记录',
            'user': user.username,
            'recommendations': []
        })

    # 2. 找到相似用户（Jaccard相似度）
    similar_users = []
    all_users = User.objects.exclude(id=user.id)

    for other_user in all_users:
        other_books = set(
            OrderItem.objects.filter(
                order__user=other_user,
                order__status__in=['已完成', '待发货']
            ).values_list('book_id', flat=True)
        )

        if not other_books:
            continue

        # 计算Jaccard相似度
        intersection = len(user_books & other_books)
        union = len(user_books | other_books)
        jaccard = intersection / union if union > 0 else 0

        if jaccard > 0:
            similar_users.append({
                'user_id': other_user.id,
                'username': other_user.username,
                'jaccard_similarity': round(jaccard, 4),
                'common_books': intersection,
                'other_books': list(other_books)[:5]
            })

    # 按相似度排序
    similar_users = sorted(similar_users, key=lambda x: x['jaccard_similarity'], reverse=True)[:5]

    # 3. 基于相似用户生成推荐
    recommendations = defaultdict(float)
    for su in similar_users:
        # 获取相似用户购买但目标用户未购买的书籍
        other_books = OrderItem.objects.filter(
            order__user_id=su['user_id'],
            order__status__in=['已完成', '待发货']
        ).exclude(
            book_id__in=user_books
        ).values('book_id').annotate(
            count=Count('id')
        )

        for book in other_books:
            # 推荐分数 = 相似度 * 购买次数
            recommendations[book['book_id']] += su['jaccard_similarity'] * book['count']

    # 获取推荐书籍详情
    recommended_books = []
    for book_id, score in sorted(recommendations.items(), key=lambda x: x[1], reverse=True)[:10]:
        try:
            book = Book.objects.get(id=book_id)
            recommended_books.append({
                'id': book.id,
                'name': book.name,
                'author': book.author or '未知',
                'price': float(book.real_price()),
                'score': round(score, 4),
                'category': book.category.name
            })
        except Book.DoesNotExist:
            pass

    return JsonResponse({
        'algorithm': '协同过滤算法 (Collaborative Filtering)',
        'description': '基于用户行为相似度进行推荐，使用Jaccard相似度计算',
        'target_user': {
            'id': user.id,
            'username': user.username,
            'purchased_books': list(user_books),
            'purchased_count': len(user_books)
        },
        'similar_users': similar_users,
        'recommendations': recommended_books,
        'formula': {
            'name': 'Jaccard相似度',
            'formula': 'J(A,B) = |A∩B| / |A∪B|',
            'explanation': '其中A是目标用户购买的书籍集合，B是其他用户购买的书籍集合'
        }
    })


@login_required
def algorithm_content_based(request):
    """基于内容的推荐算法演示"""
    book_id = request.GET.get('book_id')
    if not book_id:
        return JsonResponse({'error': '请提供书籍ID'}, status=400)
    try:
        book_id = int(book_id)
    except (TypeError, ValueError):
        return JsonResponse({'error': '书籍ID必须是整数'}, status=400)

    try:
        target_book = Book.objects.get(id=book_id)
    except Book.DoesNotExist:
        return JsonResponse({'error': '书籍不存在'}, status=404)

    # 计算书籍相似度（基于分类、作者、标签等）
    all_books = Book.objects.filter(is_active=True).exclude(id=book_id)

    similar_books = []
    for book in all_books:
        similarity_score = 0
        similarity_details = []

        # 1. 分类相似度 (权重: 0.5)
        if book.category_id == target_book.category_id:
            similarity_score += 0.5
            similarity_details.append('相同分类 (+0.5)')

        # 2. 作者相似度 (权重: 0.3)
        if book.author and target_book.author and book.author == target_book.author:
            similarity_score += 0.3
            similarity_details.append('相同作者 (+0.3)')

        # 3. 出版社相似度 (权重: 0.2)
        if book.publisher and target_book.publisher and book.publisher == target_book.publisher:
            similarity_score += 0.2
            similarity_details.append('相同出版社 (+0.2)')

        # 4. 价格相似度 (权重: 0.1)
        price_diff = abs(book.real_price() - target_book.real_price())
        if price_diff < 10:
            similarity_score += 0.1
            similarity_details.append('价格相近 (+0.1)')

        if similarity_score > 0:
            similar_books.append({
                'id': book.id,
                'name': book.name,
                'author': book.author or '未知',
                'price': float(book.real_price()),
                'category': book.category.name,
                'similarity_score': round(similarity_score, 4),
                'similarity_details': similarity_details
            })

    # 按相似度排序
    similar_books = sorted(similar_books, key=lambda x: x['similarity_score'], reverse=True)[:10]

    return JsonResponse({
        'algorithm': '基于内容的推荐算法 (Content-Based Filtering)',
        'description': '根据书籍的属性（分类、作者、出版社等）计算相似度',
        'target_book': {
            'id': target_book.id,
            'name': target_book.name,
            'author': target_book.author or '未知',
            'category': target_book.category.name,
            'price': float(target_book.real_price())
        },
        'similar_books': similar_books,
        'formula': {
            'name': '加权相似度',
            'formula': 'Sim(A,B) = w1*Cat(A,B) + w2*Auth(A,B) + w3*Pub(A,B) + w4*Price(A,B)',
            'weights': {
                '分类': 0.5,
                '作者': 0.3,
                '出版社': 0.2,
                '价格': 0.1
            }
        }
    })


@login_required
def algorithm_hybrid(request):
    """混合推荐算法演示"""
    user_id = request.GET.get('user_id')
    if not user_id:
        return JsonResponse({'error': '请提供用户ID'}, status=400)
    try:
        user_id = int(user_id)
    except (TypeError, ValueError):
        return JsonResponse({'error': '用户ID必须是整数'}, status=400)

    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return JsonResponse({'error': '用户不存在'}, status=404)

    # 1. 协同过滤推荐 (权重: 0.5)
    cf_books = {}
    user_books = set(
        OrderItem.objects.filter(
            order__user=user,
            order__status__in=['已完成', '待发货']
        ).values_list('book_id', flat=True)
    )

    if user_books:
        # 找相似用户
        similar_users = User.objects.exclude(id=user.id)
        for other_user in similar_users[:10]:
            other_books = set(
                OrderItem.objects.filter(
                    order__user=other_user,
                    order__status__in=['已完成', '待发货']
                ).values_list('book_id', flat=True)
            )
            if other_books:
                intersection = len(user_books & other_books)
                union = len(user_books | other_books)
                jaccard = intersection / union if union > 0 else 0

                if jaccard > 0:
                    for book_id in other_books - user_books:
                        cf_books[book_id] = cf_books.get(book_id, 0) + jaccard * 0.5

    # 2. 内容推荐 (权重: 0.3)
    content_books = {}
    # 获取用户喜欢的分类
    fav_categories = Book.objects.filter(
        id__in=user_books
    ).values('category_id').annotate(count=Count('id')).order_by('-count')[:2]
    fav_category_ids = [c['category_id'] for c in fav_categories]

    if fav_category_ids:
        content_books_query = Book.objects.filter(
            category_id__in=fav_category_ids,
            is_active=True
        ).exclude(id__in=user_books)

        for book in content_books_query:
            content_books[book.id] = content_books.get(book.id, 0) + 0.3

    # 3. 热门推荐 (权重: 0.2)
    hot_books = {}
    hot_books_query = Book.objects.filter(is_active=True).order_by('-sales_count', '-click_count')[:20]
    for book in hot_books_query:
        hot_books[book.id] = hot_books.get(book.id, 0) + 0.2

    # 合并推荐 (加权融合)
    all_scores = {}
    for book_id, score in cf_books.items():
        all_scores[book_id] = all_scores.get(book_id, 0) + score * 0.5
    for book_id, score in content_books.items():
        all_scores[book_id] = all_scores.get(book_id, 0) + score * 0.3
    for book_id, score in hot_books.items():
        all_scores[book_id] = all_scores.get(book_id, 0) + score * 0.2

    # 排序并获取推荐
    recommendations = []
    for book_id, score in sorted(all_scores.items(), key=lambda x: x[1], reverse=True)[:10]:
        try:
            book = Book.objects.get(id=book_id)
            # 标记推荐来源
            sources = []
            if book_id in cf_books:
                sources.append('协同过滤')
            if book_id in content_books:
                sources.append('内容推荐')
            if book_id in hot_books:
                sources.append('热门推荐')

            recommendations.append({
                'id': book.id,
                'name': book.name,
                'author': book.author or '未知',
                'price': float(book.real_price()),
                'final_score': round(score, 4),
                'sources': sources,
                'category': book.category.name
            })
        except Book.DoesNotExist:
            pass

    return JsonResponse({
        'algorithm': '混合推荐算法 (Hybrid Recommendation)',
        'description': '加权融合协同过滤、内容推荐和热门推荐三种算法',
        'target_user': {
            'id': user.id,
            'username': user.username,
            'purchased_count': len(user_books)
        },
        'algorithms': {
            'collaborative_filtering': {'weight': 0.5, 'count': len(cf_books)},
            'content_based': {'weight': 0.3, 'count': len(content_books)},
            'popularity': {'weight': 0.2, 'count': len(hot_books)}
        },
        'recommendations': recommendations,
        'formula': {
            'name': '加权融合公式',
            'formula': 'FinalScore = 0.5*CF + 0.3*CB + 0.2*POP',
            'explanation': 'CF=协同过滤分数, CB=内容推荐分数, POP=热门分数'
        }
    })


@login_required
def algorithm_behavior_analysis(request):
    """用户行为分析算法"""
    user_id = request.GET.get('user_id')
    if not user_id:
        return JsonResponse({'error': '请提供用户ID'}, status=400)
    try:
        user_id = int(user_id)
    except (TypeError, ValueError):
        return JsonResponse({'error': '用户ID必须是整数'}, status=400)

    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return JsonResponse({'error': '用户不存在'}, status=404)

    # 获取用户所有行为
    behaviors = UserBehavior.objects.filter(user=user)

    # 行为权重
    behavior_weights = {
        'purchase': 5.0,
        'favorite': 4.0,
        'add_cart': 3.0,
        'review': 2.5,
        'click': 1.0,
        'view': 0.5,
    }

    # 统计各类型行为
    behavior_stats = behaviors.values('behavior_type').annotate(
        count=Count('id')
    )

    # 计算用户兴趣得分
    interest_scores = defaultdict(float)
    time_decay_factor = 0.95  # 时间衰减因子

    for behavior in behaviors.order_by('-create_time')[:100]:
        weight = behavior_weights.get(behavior.behavior_type, 1.0)
        # 时间衰减
        days_ago = (timezone.now() - behavior.create_time).days
        time_decay = time_decay_factor ** days_ago
        interest_scores[behavior.book_id] += weight * time_decay

    # 获取兴趣最高的书籍
    top_interest = []
    for book_id, score in sorted(interest_scores.items(), key=lambda x: x[1], reverse=True)[:5]:
        try:
            book = Book.objects.get(id=book_id)
            top_interest.append({
                'id': book.id,
                'name': book.name,
                'interest_score': round(score, 4)
            })
        except Book.DoesNotExist:
            pass

    # 计算用户活跃度
    total_actions = behaviors.count()
    unique_days = behaviors.dates('create_time', 'day').count()

    # 计算行为分布
    behavior_distribution = {b['behavior_type']: b['count'] for b in behavior_stats}

    return JsonResponse({
        'algorithm': '用户行为分析算法 (User Behavior Analysis)',
        'description': '基于用户行为权重和时间衰减计算用户兴趣偏好',
        'target_user': {
            'id': user.id,
            'username': user.username
        },
        'behavior_weights': behavior_weights,
        'behavior_distribution': behavior_distribution,
        'total_actions': total_actions,
        'active_days': unique_days,
        'avg_daily_actions': round(total_actions / max(unique_days, 1), 2),
        'top_interests': top_interest,
        'formula': {
            'name': '兴趣得分公式',
            'formula': 'Score = Σ(Weight * TimeDecay)',
            'time_decay': f'TimeDecay = 0.95^days_ago',
            'explanation': '行为权重越高，时间越近，兴趣得分越高'
        }
    })


@login_required
def algorithm_search_ranking(request):
    """搜索排序算法演示"""
    keyword = request.GET.get('keyword', '')
    if not keyword:
        return JsonResponse({'error': '请提供搜索关键词'}, status=400)

    import jieba

    # 分词
    words = list(jieba.cut(keyword))
    words = [w for w in words if len(w) > 0]

    # 搜索并计算相关度
    results = []
    books = Book.objects.filter(
        Q(name__icontains=keyword) | Q(author__icontains=keyword),
        is_active=True
    )[:20]

    for book in books:
        relevance_score = 0
        score_details = []

        # 1. 名称完全匹配 (权重: 100)
        if book.name == keyword:
            relevance_score += 100
            score_details.append('名称完全匹配 (+100)')

        # 2. 名称包含关键词 (权重: 50)
        if keyword in book.name:
            relevance_score += 50
            score_details.append('名称包含关键词 (+50)')

        # 3. 分词匹配 (权重: 每个词30)
        for word in words:
            if len(word) > 1 and word in book.name:
                relevance_score += 30
                score_details.append(f'匹配分词 "{word}" (+30)')

        # 4. 作者匹配 (权重: 40)
        if book.author and keyword in book.author:
            relevance_score += 40
            score_details.append('作者匹配 (+40)')

        # 5. 分类匹配 (权重: 20)
        if keyword in book.category.name:
            relevance_score += 20
            score_details.append('分类匹配 (+20)')

        # 6. 销售热度加成 (权重: 0-10)
        hot_bonus = min(book.sales_count / 10, 10)
        relevance_score += hot_bonus
        if hot_bonus > 0:
            score_details.append(f'销量加成 (+{hot_bonus:.1f})')

        if relevance_score > 0:
            results.append({
                'id': book.id,
                'name': book.name,
                'author': book.author or '未知',
                'price': float(book.real_price()),
                'relevance_score': round(relevance_score, 2),
                'score_details': score_details,
                'sales_count': book.sales_count
            })

    # 按相关度排序
    results = sorted(results, key=lambda x: x['relevance_score'], reverse=True)[:10]

    return JsonResponse({
        'algorithm': '搜索排序算法 (Search Ranking Algorithm)',
        'description': '基于关键词匹配度、分词匹配和销售热度综合排序',
        'keyword': keyword,
        'segmented_words': words,
        'results': results,
        'total_found': len(results),
        'formula': {
            'name': '相关度评分公式',
            'formula': 'Score = ExactMatch*100 + Contains*50 + WordMatch*30 + AuthorMatch*40 + CategoryMatch*20 + SalesBonus',
            'explanation': '完全匹配权重最高，分词匹配次之，销售热度作为加成'
        }
    })


@login_required
def algorithm_popularity(request):
    """热门推荐算法演示"""
    # 计算热度分数
    books = Book.objects.filter(is_active=True).annotate(
        review_cnt=Count('reviews'),
        popularity_score=Coalesce(
            F('sales_count') * 2 + F('click_count') * 0.5 + F('review_cnt') * 1.5,
            Value(0.0),
            output_field=FloatField()
        )
    ).order_by('-popularity_score')[:20]

    results = []
    for i, book in enumerate(books):
        # 计算各维度得分
        sales_score = book.sales_count * 2
        click_score = book.click_count * 0.5
        review_score = book.get_review_count() * 1.5
        total_score = sales_score + click_score + review_score

        results.append({
            'rank': i + 1,
            'id': book.id,
            'name': book.name,
            'author': book.author or '未知',
            'sales_count': book.sales_count,
            'click_count': book.click_count,
            'review_count': book.get_review_count(),
            'scores': {
                'sales_score': round(sales_score, 2),
                'click_score': round(click_score, 2),
                'review_score': round(review_score, 2),
                'total_score': round(total_score, 2)
            }
        })

    return JsonResponse({
        'algorithm': '热门推荐算法 (Popularity Algorithm)',
        'description': '基于销量、点击量和评价数综合计算热度',
        'results': results,
        'formula': {
            'name': '热度计算公式',
            'formula': 'Popularity = Sales*2 + Clicks*0.5 + Reviews*1.5',
            'explanation': '销量权重最高(2x)，评价次之(1.5x)，点击最低(0.5x)'
        }
    })


@login_required
def algorithm_evaluation(request):
    """算法效果评估"""
    # 模拟评估数据 - 基于实际数据计算
    total_users = User.objects.count()
    total_books = Book.objects.count()
    total_interactions = UserBehavior.objects.count()
    total_purchases = OrderItem.objects.count()

    # 计算覆盖率 (推荐算法覆盖了多少书籍)
    recommended_books = Book.objects.filter(
        id__in=UserBehavior.objects.values('book_id').distinct()
    ).count()
    coverage = recommended_books / total_books if total_books > 0 else 0

    # 计算多样性 (推荐书籍的分类分布)
    category_distribution = Book.objects.values('category__name').annotate(
        count=Count('id')
    ).order_by('-count')

    # 计算新颖度 (推荐列表中非热门书籍的比例)
    hot_books = set(Book.objects.order_by('-sales_count')[:10].values_list('id', flat=True))
    all_recommended = set(UserBehavior.objects.values_list('book_id', flat=True).distinct())
    novel_books = all_recommended - hot_books
    novelty = len(novel_books) / len(all_recommended) if all_recommended else 0

    # 模拟准确率 (基于用户行为转化)
    click_books = UserBehavior.objects.filter(behavior_type='click').count()
    purchase_books = UserBehavior.objects.filter(behavior_type='purchase').count()
    precision = purchase_books / click_books if click_books > 0 else 0

    # 召回率
    total_purchased_books = OrderItem.objects.values('book_id').distinct().count()
    recall = purchase_books / total_purchased_books if total_purchased_books > 0 else 0

    return JsonResponse({
        'algorithm': '推荐系统效果评估 (Recommendation Evaluation)',
        'metrics': {
            'precision': {
                'value': round(precision, 4),
                'percentage': f"{round(precision * 100, 2)}%",
                'description': '准确率 = 购买数 / 点击数',
                'formula': 'Precision = Purchases / Clicks'
            },
            'recall': {
                'value': round(recall, 4),
                'percentage': f"{round(recall * 100, 2)}%",
                'description': '召回率 = 购买数 / 总购买书籍数',
                'formula': 'Recall = Purchases / TotalPurchasedBooks'
            },
            'coverage': {
                'value': round(coverage, 4),
                'percentage': f"{round(coverage * 100, 2)}%",
                'description': '覆盖率 = 推荐的书籍数 / 总书籍数',
                'formula': 'Coverage = RecommendedBooks / TotalBooks'
            },
            'novelty': {
                'value': round(novelty, 4),
                'percentage': f"{round(novelty * 100, 2)}%",
                'description': '新颖度 = 非热门推荐数 / 总推荐数',
                'formula': 'Novelty = NovelBooks / TotalRecommended'
            }
        },
        'data': {
            'total_users': total_users,
            'total_books': total_books,
            'total_interactions': total_interactions,
            'total_purchases': total_purchases,
            'recommended_books': recommended_books,
            'category_distribution': list(category_distribution)
        }
    })