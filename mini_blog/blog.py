import os
import sys
from django.conf import settings
from django.http import HttpResponse
from django.urls import path
from django.shortcuts import render
from django.core.management import execute_from_command_line

# Minimal Django settings
BASE_DIR = os.path.dirname(__file__)
settings.configure(
    DEBUG=True,
    SECRET_KEY='mini-blog-secret',
    ROOT_URLCONF=__name__,
    TEMPLATES=[{
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR],
    }],
    ALLOWED_HOSTS=['*']
)

# Simple manual posts
posts = [
    {'title': 'My First Post', 'content': 'Hello! This is my first blog post.'},
    {'title': 'Another Post', 'content': 'Here is another post content.'},
]

# View function
def home(request):
    return render(request, 'home.html', {'posts': posts})

# URL patterns
urlpatterns = [
    path('', home),
]

# Run server
if __name__ == "__main__":
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', '__main__')
    execute_from_command_line(sys.argv)
