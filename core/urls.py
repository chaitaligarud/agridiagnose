
from django.urls import path
from . import views

urlpatterns = [
path('', views.index, name='index'),
path('features/', views.features, name='features'),
path('about/', views.about, name='about'),
path('contact/', views.contact, name='contact'),
path('upload/', views.upload_image, name='upload'),
path("signup/", views.signup, name="signup"),
path("login/", views.login_view, name="login"),
path("logout/", views.logout_view, name="logout")
]



