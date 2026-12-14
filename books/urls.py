from django.urls import path
from . import views
from . import test_views
from . import algorithm_views

urlpatterns = [
    # 原有URL
    path("", views.index, name="index"),
    path("register/", views.register, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("cart/", views.cart, name="cart"),
    path("add_cart/", views.add_cart, name="add_cart"),
    path("del_cart/", views.del_cart, name="del_cart"),
    path("checkout/", views.checkout, name="checkout"),
    path("order_list/", views.order_list, name="order_list"),
    path("submit_after_sale/", views.submit_after_sale, name="submit_after_sale"),
    path("submit_review/", views.submit_review, name="submit_review"),

    # ============ 书籍详情页 ============
    path("book/<int:book_id>/", views.book_detail, name="book_detail"),

    # ============ 收藏相关 ============
    path("toggle_favorite/", views.toggle_favorite, name="toggle_favorite"),
    path("get_favorites/", views.get_favorites, name="get_favorites"),

    # ============ 立即购买 ============
    path("buy_now/", views.buy_now, name="buy_now"),

    # ============ 测试URL ============
    path("test/models/", test_views.test_models, name="test_models"),
    path("test/recommend/", test_views.test_recommend, name="test_recommend"),
    path("test/record_behavior/", test_views.test_record_behavior, name="test_record_behavior"),
    path("test/stats/", test_views.test_stats, name="test_stats"),

    # ============ 算法展示URL ============
    path("algorithm/showcase/", algorithm_views.algorithm_showcase, name="algorithm_showcase"),
    path("algorithm/cf/", algorithm_views.algorithm_collaborative_filtering, name="algorithm_cf"),
    path("algorithm/cb/", algorithm_views.algorithm_content_based, name="algorithm_cb"),
    path("algorithm/hybrid/", algorithm_views.algorithm_hybrid, name="algorithm_hybrid"),
    path("algorithm/behavior/", algorithm_views.algorithm_behavior_analysis, name="algorithm_behavior"),
    path("algorithm/search/", algorithm_views.algorithm_search_ranking, name="algorithm_search"),
    path("algorithm/popularity/", algorithm_views.algorithm_popularity, name="algorithm_popularity"),
    path("algorithm/evaluation/", algorithm_views.algorithm_evaluation, name="algorithm_evaluation"),
]