from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.utils import timezone
from django.http import JsonResponse
from django.db.models import F, Q, Value, FloatField, Case, When
from django.db.models.functions import Coalesce
import random
from .models import User, Book, BookCategory, Cart, Order, OrderItem, AfterSale, BookFavorite, BookReview, UserBehavior
from .forms import RegisterForm, LoginForm, CheckoutForm, AfterSaleForm
from .recommend import RecommendEngine


# 商城首页
def index(request):
    keyword = request.GET.get("keyword", "")
    cid = request.GET.get("cid", "")
    sort = request.GET.get("sort", "default")

    # 获取分类列表
    category_list = BookCategory.objects.all()

    # 智能搜索
    if keyword:
        book_list = RecommendEngine.get_smart_search(keyword)
    else:
        book_list = Book.objects.filter(is_active=True).select_related('category')

    # 分类筛选
    if cid:
        book_list = book_list.filter(category_id=cid)

    # 智能排序 - 修复：使用数据库字段或 annotate
    if sort == 'price_asc':
        # 使用 price * discount 作为实际价格排序
        book_list = book_list.annotate(
            real_price_value=F('price') * F('discount')
        ).order_by('real_price_value')
    elif sort == 'price_desc':
        book_list = book_list.annotate(
            real_price_value=F('price') * F('discount')
        ).order_by('-real_price_value')
    elif sort == 'sales':
        book_list = book_list.order_by('-sales_count')
    elif sort == 'rating':
        # 使用 annotate 添加平均评分字段
        from django.db.models import Avg
        book_list = book_list.annotate(
            avg_rating=Coalesce(Avg('reviews__rating'), Value(0.0))
        ).order_by('-avg_rating')
    elif sort == 'newest':
        book_list = book_list.order_by('-create_time')
    else:
        book_list = book_list.order_by('-create_time')

    # 搜索建议（用于AJAX）
    suggestions = []
    if keyword:
        suggestions = RecommendEngine.get_search_suggestions(keyword)

    # 获取分类名称
    category_name = None
    if cid:
        try:
            category_name = BookCategory.objects.get(id=cid).name
        except:
            pass

    return render(request, "books/index.html", {
        'book_list': book_list,
        'category_list': category_list,
        'keyword': keyword,
        'cid': cid,
        'sort': sort,
        'suggestions': suggestions,
        'category_name': category_name,
    })


# 用户注册
def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.save()
            return redirect("login")
    else:
        form = RegisterForm()
    return render(request, "books/register.html", {"form": form})


# 用户登录
def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password"]
            )
            if user:
                login(request, user)
                # 记录登录行为
                return redirect("index")
            form.add_error("", "用户名或密码错误")
    else:
        form = LoginForm()
    return render(request, "books/login.html", {"form": form})


# 退出登录
def logout_view(request):
    logout(request)
    return redirect("index")


# 书籍详情页
def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id, is_active=True)
    reviews = BookReview.objects.filter(book=book, is_show=True).order_by('-create_time')[:10]
    related_books = RecommendEngine.get_related_books(book)

    # 记录浏览行为
    if request.user.is_authenticated:
        RecommendEngine.record_behavior(request.user, book, 'view', request)
    else:
        # 增加点击量（原子更新，避免 F 表达式对象写入模板）
        Book.objects.filter(id=book.id).update(click_count=F('click_count') + 1)
        book.refresh_from_db()

    return render(request, "books/book_detail.html", {
        'book': book,
        'reviews': reviews,
        'related_books': related_books,
    })


# 切换收藏
@login_required
def toggle_favorite(request):
    if request.method == 'POST':
        book_id = request.POST.get('book_id')
        book = get_object_or_404(Book, id=book_id)
        favorite, created = BookFavorite.objects.get_or_create(
            user=request.user,
            book=book
        )
        if not created:
            favorite.delete()
            # 记录取消收藏行为
            RecommendEngine.record_behavior(request.user, book, 'unfavorite', request)
            return JsonResponse({'status': 'success', 'action': 'removed'})
        else:
            # 记录收藏行为
            RecommendEngine.record_behavior(request.user, book, 'favorite', request)
            return JsonResponse({'status': 'success', 'action': 'added'})
    return JsonResponse({'status': 'error'}, status=400)


# 获取用户收藏
@login_required
def get_favorites(request):
    favorites = BookFavorite.objects.filter(user=request.user).values_list('book_id', flat=True)
    return JsonResponse({
        'status': 'success',
        'favorites': list(favorites)
    })


# 购物车页面
@login_required
def cart(request):
    cart_data = Cart.objects.filter(user=request.user).select_related("book")
    total_money = sum(item.book.real_price() * item.num for item in cart_data)
    return render(request, "books/cart.html", locals())


# 添加商品到购物车
@login_required
def add_cart(request):
    bid = request.GET.get("bid")
    num = int(request.GET.get("num", 1))
    book = get_object_or_404(Book, id=bid)
    cart_obj, created = Cart.objects.get_or_create(user=request.user, book=book)
    cart_obj.num += num
    cart_obj.save()
    # 记录加入购物车行为
    RecommendEngine.record_behavior(request.user, book, 'add_cart', request)
    return redirect("cart")


# 删除购物车商品
@login_required
def del_cart(request):
    cid = request.GET.get("cid")
    Cart.objects.filter(id=cid, user=request.user).delete()
    return redirect("cart")


# 订单结算页面
@login_required
def checkout(request):
    cart_data = Cart.objects.filter(user=request.user).select_related("book")
    if not cart_data:
        return redirect("cart")
    total_money = sum(item.book.real_price() * item.num for item in cart_data)

    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                # 加行锁锁定书籍，校验库存防止超卖
                cart_items = list(cart_data)
                locked_books = {
                    b.id: b for b in Book.objects.select_for_update().filter(
                        id__in=[i.book_id for i in cart_items]
                    )
                }
                for item in cart_items:
                    book = locked_books[item.book_id]
                    if book.stock < item.num:
                        form.add_error(None, f"《{book.name}》库存不足，仅剩 {book.stock} 件")
                        return render(request, "books/checkout.html", locals())

                order_no = f"ORD{timezone.now().strftime('%Y%m%d%H%M%S')}{random.randint(100, 999)}"
                order = Order.objects.create(
                    user=request.user,
                    order_no=order_no,
                    total_price=total_money,
                    address=form.cleaned_data["address"],
                    phone=form.cleaned_data["phone"]
                )
                # 写入订单详情 + 扣库存
                for item in cart_items:
                    book = locked_books[item.book_id]
                    OrderItem.objects.create(
                        order=order,
                        book=book,
                        book_name=book.name,
                        price=book.real_price(),
                        num=item.num,
                        cover=book.cover
                    )
                    book.stock -= item.num
                    book.save(update_fields=['stock'])
                    # 记录购买行为
                    RecommendEngine.record_behavior(request.user, book, 'purchase', request)

                # 清空当前用户购物车
                cart_data.delete()
                return redirect("order_list")
    else:
        form = CheckoutForm(instance=request.user)
    return render(request, "books/checkout.html", locals())


# 立即购买
@login_required
def buy_now(request):
    bid = request.GET.get('bid')
    num = int(request.GET.get('num', 1))
    book = get_object_or_404(Book, id=bid)

    with transaction.atomic():
        # 加行锁并复检库存，防止并发超卖
        book = Book.objects.select_for_update().get(id=book.id)
        if book.stock < num:
            return JsonResponse({'status': 'error', 'message': '库存不足'}, status=400)

        order_no = f"ORD{timezone.now().strftime('%Y%m%d%H%M%S')}{random.randint(100, 999)}"
        total_price = book.real_price() * num

        order = Order.objects.create(
            user=request.user,
            order_no=order_no,
            total_price=total_price,
            address=request.user.address or '请填写收货地址',
            phone=request.user.phone or '请填写联系电话',
            status='待付款'
        )

        OrderItem.objects.create(
            order=order,
            book=book,
            book_name=book.name,
            price=book.real_price(),
            num=num,
            cover=book.cover
        )

        # 扣库存
        book.stock -= num
        book.save(update_fields=['stock'])
        # 记录购买行为
        RecommendEngine.record_behavior(request.user, book, 'purchase', request)

    return redirect('order_list')


# 我的订单
@login_required
def order_list(request):
    order_data = Order.objects.filter(user=request.user).prefetch_related("items").order_by('-create_time')
    sale_order_ids = AfterSale.objects.filter(user=request.user).values_list("order_id", flat=True)
    return render(request, "books/order_list.html", {"orders": order_data, "sale_order_ids": sale_order_ids})


# 提交售后申请
@login_required
def submit_after_sale(request):
    if request.method == "POST":
        form = AfterSaleForm(request.POST)
        order_id = request.POST.get("order_id")
        order = get_object_or_404(Order, id=order_id, user=request.user)
        if form.is_valid():
            AfterSale.objects.create(
                user=request.user,
                order=order,
                sale_type=form.cleaned_data["sale_type"],
                content=form.cleaned_data["content"]
            )
    return redirect("order_list")


# 提交评价
@login_required
def submit_review(request):
    if request.method == "POST":
        book_id = request.POST.get("book_id")
        order_id = request.POST.get("order_id")
        rating = int(request.POST.get("rating", 5))
        content = request.POST.get("content", "")

        book = get_object_or_404(Book, id=book_id)
        order = get_object_or_404(Order, id=order_id, user=request.user)

        review = BookReview.objects.create(
            book=book,
            user=request.user,
            order=order,
            rating=rating,
            content=content
        )
        # 记录评价行为
        RecommendEngine.record_behavior(request.user, book, 'review', request)

        return JsonResponse({'status': 'success', 'message': '评价成功！'})

    return JsonResponse({'status': 'error'}, status=400)