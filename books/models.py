from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
import datetime


# 自定义用户表（扩展）
class User(AbstractUser):
    phone = models.CharField(max_length=11, blank=True, verbose_name="手机号")
    address = models.TextField(blank=True, verbose_name="收货地址")
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name="头像")
    email = models.EmailField(blank=True, verbose_name="邮箱")

    def __str__(self):
        return self.username

    class Meta:
        verbose_name = "用户"
        verbose_name_plural = "用户"


# 书籍分类
class BookCategory(models.Model):
    name = models.CharField(max_length=50, verbose_name="分类名称")
    icon = models.CharField(max_length=50, blank=True, help_text="Font Awesome图标类名", verbose_name="图标")
    sort_order = models.IntegerField(default=0, verbose_name="排序")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "书籍分类"
        verbose_name_plural = "书籍分类"
        ordering = ['sort_order']


# 书籍商品（扩展）
class Book(models.Model):
    name = models.CharField(max_length=100, verbose_name="书籍名称")
    category = models.ForeignKey(BookCategory, on_delete=models.CASCADE, verbose_name="所属分类")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="售价")
    original_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, verbose_name="原价")
    stock = models.IntegerField(default=0, verbose_name="库存")
    cover = models.ImageField(upload_to='book_covers/', blank=True, null=True, default='book_covers/default.jpg',
                              verbose_name="封面图片")
    discount = models.FloatField(default=1.0, verbose_name="折扣")
    description = models.TextField(blank=True, verbose_name="书籍描述")
    author = models.CharField(max_length=100, blank=True, verbose_name="作者")
    publisher = models.CharField(max_length=100, blank=True, verbose_name="出版社")
    publish_date = models.DateField(blank=True, null=True, verbose_name="出版日期")
    pages = models.IntegerField(blank=True, null=True, verbose_name="页数")
    isbn = models.CharField(max_length=13, blank=True, verbose_name="ISBN号")
    click_count = models.IntegerField(default=0, verbose_name="点击量")
    sales_count = models.IntegerField(default=0, verbose_name="销量")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="上架时间")
    update_time = models.DateTimeField(auto_now=True, verbose_name="更新时间")
    is_active = models.BooleanField(default=True, verbose_name="是否上架")
    warning_stock = models.IntegerField(default=10, verbose_name="库存预警阈值")

    def real_price(self):
        return round(float(self.price) * self.discount, 2)

    def get_average_rating(self):
        reviews = self.reviews.all()
        if reviews:
            return round(sum(r.rating for r in reviews) / len(reviews), 1)
        return 0

    def get_review_count(self):
        return self.reviews.count()

    def is_low_stock(self):
        return self.stock <= self.warning_stock

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "书籍"
        verbose_name_plural = "书籍"
        ordering = ['-create_time']


# 购物车
class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="所属用户")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name="书籍")
    num = models.IntegerField(default=1, verbose_name="购买数量")
    add_time = models.DateTimeField(auto_now_add=True, verbose_name="添加时间")

    def subtotal(self):
        return self.book.real_price() * self.num

    class Meta:
        verbose_name = "购物车"
        verbose_name_plural = "购物车"
        unique_together = ['user', 'book']


# 订单主表（扩展）
class Order(models.Model):
    STATUS_CHOICE = (
        ("待付款", "待付款"),
        ("待发货", "待发货"),
        ("已发货", "已发货"),
        ("已完成", "已完成"),
        ("已取消", "已取消"),
        ("售后中", "售后中"),
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="下单用户")
    order_no = models.CharField(max_length=30, unique=True, verbose_name="订单编号")
    total_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="订单总价")
    address = models.TextField(verbose_name="收货地址")
    phone = models.CharField(max_length=11, verbose_name="联系电话")
    status = models.CharField(max_length=10, choices=STATUS_CHOICE, default="待付款", verbose_name="订单状态")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="下单时间")
    pay_time = models.DateTimeField(blank=True, null=True, verbose_name="支付时间")
    ship_time = models.DateTimeField(blank=True, null=True, verbose_name="发货时间")
    complete_time = models.DateTimeField(blank=True, null=True, verbose_name="完成时间")

    class Meta:
        verbose_name = "订单"
        verbose_name_plural = "订单"
        ordering = ['-create_time']


# 订单详情表
class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE, verbose_name="所属订单")
    book = models.ForeignKey(Book, on_delete=models.SET_NULL, null=True, verbose_name="书籍")
    book_name = models.CharField(max_length=100, verbose_name="书籍名称")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="下单单价")
    num = models.IntegerField(verbose_name="购买数量")
    cover = models.ImageField(upload_to='order_items/', blank=True, null=True, verbose_name="商品封面")

    def subtotal(self):
        return self.price * self.num

    class Meta:
        verbose_name = "订单详情"
        verbose_name_plural = "订单详情"


# 售后工单
class AfterSale(models.Model):
    SALE_TYPE_CHOICE = (
        ("仅退款", "仅退款"),
        ("退货退款", "退货退款")
    )
    STATUS_CHOICE = (
        ("审核中", "审核中"),
        ("已通过", "已通过"),
        ("已拒绝", "已拒绝"),
        ("已完成", "已完成"),
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="申请人")
    order = models.ForeignKey(Order, on_delete=models.CASCADE, verbose_name="关联订单")
    order_item = models.ForeignKey(OrderItem, on_delete=models.CASCADE, blank=True, null=True, verbose_name="关联商品")
    sale_type = models.CharField(max_length=10, choices=SALE_TYPE_CHOICE, verbose_name="售后类型")
    content = models.TextField(verbose_name="问题描述")
    status = models.CharField(max_length=10, choices=STATUS_CHOICE, default="审核中", verbose_name="工单状态")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="申请时间")
    handle_time = models.DateTimeField(blank=True, null=True, verbose_name="处理时间")
    handle_remark = models.TextField(blank=True, verbose_name="处理备注")

    class Meta:
        verbose_name = "售后工单"
        verbose_name_plural = "售后工单"
        ordering = ['-create_time']


# 书籍评价/评论
class BookReview(models.Model):
    RATING_CHOICE = (
        (1, '⭐很差'),
        (2, '⭐较差'),
        (3, '⭐⭐⭐一般'),
        (4, '⭐⭐⭐⭐好'),
        (5, '⭐⭐⭐⭐⭐很好'),
    )
    book = models.ForeignKey(Book, related_name='reviews', on_delete=models.CASCADE, verbose_name="书籍")
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="用户")
    order = models.ForeignKey(Order, on_delete=models.SET_NULL, null=True, verbose_name="关联订单")
    rating = models.IntegerField(choices=RATING_CHOICE, verbose_name="评分")
    content = models.TextField(verbose_name="评价内容")
    images = models.JSONField(default=list, blank=True, verbose_name="评价图片")
    is_anonymous = models.BooleanField(default=False, verbose_name="匿名评价")
    like_count = models.IntegerField(default=0, verbose_name="点赞数")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="评价时间")
    update_time = models.DateTimeField(auto_now=True, verbose_name="更新时间")
    is_show = models.BooleanField(default=True, verbose_name="是否显示")

    class Meta:
        verbose_name = "书籍评价"
        verbose_name_plural = "书籍评价"
        ordering = ['-create_time']

    def __str__(self):
        return f"{self.user.username} 评价 {self.book.name}"


# 书籍收藏
class BookFavorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="用户")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name="书籍")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="收藏时间")

    class Meta:
        verbose_name = "书籍收藏"
        verbose_name_plural = "书籍收藏"
        unique_together = ['user', 'book']

    def __str__(self):
        return f"{self.user.username} 收藏 {self.book.name}"


# 用户行为记录（用于智能推荐）
class UserBehavior(models.Model):
    BEHAVIOR_TYPE = (
        ('view', '浏览'),
        ('click', '点击'),
        ('add_cart', '加入购物车'),
        ('favorite', '收藏'),
        ('purchase', '购买'),
        ('review', '评价'),
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="用户")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name="书籍")
    behavior_type = models.CharField(max_length=20, choices=BEHAVIOR_TYPE, verbose_name="行为类型")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="行为时间")
    session_id = models.CharField(max_length=100, blank=True, null=True, verbose_name="会话ID")
    ip_address = models.GenericIPAddressField(blank=True, null=True, verbose_name="IP地址")

    class Meta:
        verbose_name = "用户行为"
        verbose_name_plural = "用户行为"
        ordering = ['-create_time']
        indexes = [
            models.Index(fields=['user', 'book', 'behavior_type']),
            models.Index(fields=['create_time']),
        ]


# 系统配置
class SystemConfig(models.Model):
    CONFIG_TYPE = (
        ('stock_warning', '库存预警'),
        ('system', '系统设置'),
        ('recommend', '推荐算法'),
    )
    key = models.CharField(max_length=100, unique=True, verbose_name="配置键")
    value = models.TextField(verbose_name="配置值")
    config_type = models.CharField(max_length=20, choices=CONFIG_TYPE, default='system', verbose_name="配置类型")
    description = models.CharField(max_length=200, blank=True, verbose_name="描述")
    update_time = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        verbose_name = "系统配置"
        verbose_name_plural = "系统配置"


# 库存预警记录
class StockWarningLog(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name="书籍")
    stock_before = models.IntegerField(verbose_name="预警前库存")
    stock_after = models.IntegerField(verbose_name="预警后库存")
    warning_type = models.CharField(max_length=20, choices=(
        ('low_stock', '库存不足'),
        ('out_of_stock', '缺货'),
        ('restock', '补货'),
    ), verbose_name="预警类型")
    is_handled = models.BooleanField(default=False, verbose_name="是否处理")
    handle_time = models.DateTimeField(blank=True, null=True, verbose_name="处理时间")
    handle_remark = models.TextField(blank=True, verbose_name="处理备注")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    class Meta:
        verbose_name = "库存预警记录"
        verbose_name_plural = "库存预警记录"
        ordering = ['-create_time']