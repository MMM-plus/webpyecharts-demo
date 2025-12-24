from django.urls import path
from . import views

urlpatterns = [
    path('line_tag/', views.LineTaglViews.as_view(), name='line_tag'),
    path('index/', views.LineViews.as_view(), name='index'),
]
