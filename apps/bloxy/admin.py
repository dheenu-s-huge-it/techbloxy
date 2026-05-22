from django.contrib import admin
from .models import PostCategories, BlogPost, PostComments, PostDetails

# Register your models here.

# It creates search filter, search field and what to display in admin panel http://127.0.0.1:8000/admin
# admin.site.register(BlogPost) 
@admin.register(BlogPost)
class PostAdmin(admin.ModelAdmin):
    list_display = ('data_uniq_id', 'post_title', 'post_published', 'post_created_at', 'post_updated_at', 'post_category_id')
    list_filter = ('post_published', 'post_body')
    search_fields = ('post_title', 'post_body')
    

admin.site.register(PostCategories)
# admin.site.register(BlogPost)
# admin.site.register(Post)
admin.site.register(PostDetails)
admin.site.register(PostComments)
