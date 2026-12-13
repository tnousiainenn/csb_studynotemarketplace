"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.urls import path
from webapplication.views import homePageView, registerView, loginView, logoutView, createNoteView, noteView, editNoteView, deleteNoteView, profileView, searchView, buyNoteView, transferView 

urlpatterns = [
    path('', homePageView, name='home'),
    path('register/', registerView, name='register'),
    path('login/', loginView, name='login'),
    path('logout/', logoutView, name='logout'),
    path('profile/<int:user_id>/', profileView, name='profile'),
    path('search/', searchView, name='search'),

    path('note/<int:post_id>/', noteView, name='note'),
    path('create/', createNoteView, name='create'),
    path('edit/<int:post_id>/', editNoteView, name='edit'),
    path('delete/<int:post_id>/', deleteNoteView, name='delete'),

    path('buy/<int:post_id>/', buyNoteView, name='buy'),
    path('transfer/', transferView, name='transfer'),

]
