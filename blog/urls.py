from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post-list-html'),
    path('api/', views.PostListView.as_view(), name='post-list-api'),
]
