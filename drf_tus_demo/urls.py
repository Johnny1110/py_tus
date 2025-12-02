"""
URL configuration for drf_tus_demo project.

tus 協議的 URL 結構：
- POST   /api/upload/files/     → 建立上傳任務
- HEAD   /api/upload/files/{id} → 查詢上傳進度
- PATCH  /api/upload/files/{id} → 上傳資料
- DELETE /api/upload/files/{id} → 取消上傳
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    # drf-tus 上傳端點
    # 這會自動建立 /api/upload/files/ 相關的路由
    path('api/upload/', include('rest_framework_tus.urls', namespace='rest_framework_tus')),

    # 我們自己的 app（包含前端測試頁面）
    path('', include('upload_app.urls')),
]

# 開發環境提供 media 檔案
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])