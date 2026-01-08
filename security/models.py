from django.db import models

class AttackLog(models.Model):
    ip = models.GenericIPAddressField()
    attack_type = models.CharField(max_length=100)
    timestamp = models.DateTimeField(auto_now_add=True)

class BlockedIP(models.Model):
    ip = models.GenericIPAddressField()
    blocked_at = models.DateTimeField(auto_now_add=True)

class FileChange(models.Model):
    file_path = models.CharField(max_length=255)
    change_type = models.CharField(max_length=50)
    detected_at = models.DateTimeField(auto_now_add=True)
