# Корневой файл urls.py

# Импортируем встроенные функции include() и path().
from django.urls import include, path

urlpatterns = [
    path('', include('blog.urls')),
    path('posts/<int:id>/', include('blog.urls')),
    path('category/<slug:category_slug>/', include('blog.urls')),
    path('', include('pages.urls')),
]
