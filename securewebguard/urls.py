from django.contrib import admin
from django.urls import path
from security import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.dashboard),
    path('unblock/<int:id>/', views.unblock_ip),
]
