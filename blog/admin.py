from django.contrib import admin
from .models import Post,Comment
# Register your models here.


class PostAdmin(admin.ModelAdmin):
    list_display=['title','status','about','update_time','views','author']
    
class CommentAdmin(admin.ModelAdmin):
    list_display=['created','author','text']
    
admin.site.register(Comment,CommentAdmin)
admin.site.register(Post,PostAdmin)