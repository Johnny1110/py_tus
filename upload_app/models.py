from rest_framework_tus.models import AbstractUpload


class FrizoUpload(AbstractUpload):
    """自訂的上傳 Model"""

    class Meta:
        db_table = 'frizo_upload_table'  # 自訂表名
        # 或者用預設命名規則，表名會是 your_app_myupload