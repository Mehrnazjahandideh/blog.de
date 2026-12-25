from django.urls import path
from .views import *

urlpatterns = [
    path('',post_list,name='post_list'),
    path('<int:post_id>/',post_detail,name='detail'),
    path('edit-comment/<int:comment_id>/',edit_comment,name='edit_comment'),
    path('delete-comment/<int:comment_id>/', delete_comment, name='delete_comment'),
]
