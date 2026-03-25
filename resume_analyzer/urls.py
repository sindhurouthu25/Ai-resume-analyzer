from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from analyzer import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.upload_resume, name='upload'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)