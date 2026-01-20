from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.CustomLogoutView.as_view(), name='logout'),
    path('', views.dashboard, name='dashboard'),
    path('catalog/', views.control_catalog, name='catalog'),
    path('control/<int:control_id>/', views.control_detail, name='control_detail'),
    path('control/<int:control_id>/add-evidence/', views.add_evidence, name='add_evidence'),
    path('export/', views.export_package, name='export_package'),
]