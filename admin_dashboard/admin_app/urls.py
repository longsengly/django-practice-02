from django.urls import path, include
from .views import login_view, logout_view, dashboard

urlpatterns = [
    path('',dashboard, name = 'dashboard'),
    path('login/', login_view, name='login'),
    # path('index.html', views.dashboard),
]