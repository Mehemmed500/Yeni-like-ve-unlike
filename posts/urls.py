from django.urls import path
from . import views

urlpatterns = [
    path('report/<slug:slug>/', views.report_post, name = "report-post"),
    path('kitablar/', views.kitablar, name = 'kitablar'),
    path('post/<slug:slug>/like/', views.like_post, name="like-post"),
    path('post/<slug:slug>/unlike/', views.unlike_post, name = "unlike-post"),
    path('post/<slug:slug>/', views.post, name="post-detail")
]