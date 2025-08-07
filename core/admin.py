from django.contrib import admin
from .models import Category, Restaurant, FoodItem, Order, OrderItem

# Inline for order items within order admin
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0  # no empty rows by default
    readonly_fields = ['subtotal']
    can_delete = False

# Order admin with inline items
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'restaurant', 'total_amount', 'status', 'ordered_at']
    list_filter = ['status', 'ordered_at']
    search_fields = ['user__username', 'restaurant__name']
    inlines = [OrderItemInline]


class FoodItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'restaurant', 'price', 'is_available']
    list_filter = ['restaurant', 'is_available']
    search_fields = ['name', 'restaurant__name']


class RestaurantAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'phone']
    search_fields = ['name', 'category__name']


class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']


from django.contrib import admin
from .models import UserProfile

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'full_name', 'phone_number')



admin.site.register(Category, CategoryAdmin)
admin.site.register(Restaurant, RestaurantAdmin)
admin.site.register(FoodItem, FoodItemAdmin)
admin.site.register(Order, OrderAdmin)
