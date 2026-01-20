from django.contrib import admin
from base.models import categories
from base.models import Articles

# Register your models here.

# class categoryAdmin(admin.ModelAdmin):
#     list_display = ('category', 'created_at', 'updated_at')
# admin.site.register(categories,categoryAdmin)
admin.site.register(categories)
class ArticleAdmin(admin.ModelAdmin):
    list_display=['title','slug','image','category','author','status','is_trending']
    prepopulated_fields={'slug':('title',)}
admin.site.register(Articles,ArticleAdmin)
