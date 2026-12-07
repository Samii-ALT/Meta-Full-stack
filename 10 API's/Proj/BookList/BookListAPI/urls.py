from django.urls import path
from . import views

urlpatterns = [
    # path('books/', views.Books),
    path('books/', views.BookList.as_view())
]