"""
upload_app URL Configuration
"""

from django.urls import path
from . import views

urlpatterns = [
    # 前端測試頁面
    path('', views.upload_demo, name='upload_demo'),

    # API：列出所有已上傳的檔案
    path('api/files/', views.list_uploads, name='list_uploads'),
]