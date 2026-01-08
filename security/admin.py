from django.contrib import admin
from .models import AttackLog, BlockedIP, FileChange

admin.site.register(AttackLog)
admin.site.register(BlockedIP)
admin.site.register(FileChange)
