"""
upload_app views

提供：
1. 前端測試頁面
2. 查詢已上傳檔案的 API
"""

from django.shortcuts import render
from django.http import JsonResponse
from rest_framework_tus.models import get_upload_model

# 取得 drf-tus 的 Upload Model
Upload = get_upload_model()


def upload_demo(request):
    """
    前端測試頁面
    """
    return render(request, 'upload_demo.html')


def list_uploads(request):
    """
    列出所有已完成上傳的檔案

    drf-tus 的 Upload model 有以下重要欄位：
    - guid: 唯一識別碼
    - filename: 原始檔名
    - upload_length: 檔案大小
    - upload_offset: 已上傳大小
    - state: 上傳狀態
    - uploaded_file: 最終存儲的檔案

    drf-tus 使用 rest_framework_tus.states 定義狀態：
    - INITIAL = 'initial'
    - RECEIVING = 'receiving'
    - SAVING = 'saving'
    - DONE = 'done'
    """
    # 方法 1：直接用字串（最簡單）
    uploads = Upload.objects.filter(state='done').order_by('-expires')

    # 方法 2：如果想用常數，可以 import states
    # from rest_framework_tus import states
    # uploads = Upload.objects.filter(state=states.DONE).order_by('-created')

    data = []
    for upload in uploads:
        data.append({
            'id': str(upload.guid),
            'filename': upload.filename,
            'size': upload.upload_length,
            'size_readable': _format_size(upload.upload_length),
            'state': upload.state,
            'expires': upload.expires.isoformat() if upload.expires else None,
            'file_url': upload.uploaded_file.url if upload.uploaded_file else None,
        })

    return JsonResponse({'uploads': data})


def _format_size(size_bytes):
    """將 bytes 轉換成可讀的格式"""
    if size_bytes is None:
        return 'Unknown'

    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0

    return f"{size_bytes:.2f} PB"