from django.urls import path
from . import views

urlpatterns = [
    path('posts/', views.post_detail_view),
    path('posts/<int:pk>/', views.post_detail_view),
    path('posts/<int:post_id>/comments/', views.comment_list_create_view),
]
