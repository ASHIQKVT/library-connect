from django.urls import path
from . import views 

urlpatterns = [
    path('', views.college_home, name='college_home'),
    path('library/', views.book_list, name='book_list'),
    path('issue/<int:book_id>/', views.issue_book, name='issue_book'), 
    path('return/<int:book_id>/', views.return_book, name='return_book'),
    
    # New: Book Detail URL
    path('book/<int:book_id>/', views.book_detail, name='book_detail'), 
    path('register/', views.register, name='register'), 

]

    
