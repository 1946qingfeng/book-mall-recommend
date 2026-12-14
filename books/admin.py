from django.contrib import admin
from .models import User, BookCategory, Book, Cart, Order, OrderItem, AfterSale

# 自定义用户后台展示
class UserAdmin(admin.ModelAdmin):
    list_display = ['id', 'username', 'phone', 'address', 'is_staff']

# 书籍分类后台配置
class BookCategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']

# ============ 修改书籍后台配置 ============
class BookAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'category', 'price', 'stock', 'discount', 'create_time']
    # 添加这个：指定在添加/编辑页面显示的字段
    fields = ['name', 'category', 'price', 'stock', 'cover', 'discount']
    # 或者使用 fieldsets 分组显示
    # fieldsets = (
    #     ('基本信息', {
    #         'fields': ('name', 'category', 'price', 'stock')
    #     }),
    #     ('图片和折扣', {
    #         'fields': ('cover', 'discount')
    #     }),
    # )

# 订单后台配置
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'order_no', 'user', 'total_price', 'phone', 'status', 'create_time']

# 注册模型
admin.site.register(User, UserAdmin)
admin.site.register(BookCategory, BookCategoryAdmin)
admin.site.register(Book, BookAdmin)
admin.site.register(Cart)
admin.site.register(Order, OrderAdmin)
admin.site.register(OrderItem)
admin.site.register(AfterSale)