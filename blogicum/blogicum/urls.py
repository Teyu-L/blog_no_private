# Корневой файл urls.py

# Импортируем встроенные функции include() и path().
from django.urls import include, path

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('blog.urls')),
    path('pages/', include('pages.urls'))
]
