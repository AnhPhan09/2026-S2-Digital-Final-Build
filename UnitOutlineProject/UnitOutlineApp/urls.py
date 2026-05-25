from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('add/', views.add_unit, name='add_unit'),
    path('edit/<int:unit_id>/', views.edit_unit, name='edit_unit'),
    path('history/<int:unit_id>/', views.version_history, name='version_history'),
    path('preview/<int:unit_id>/', views.preview_unit, name='preview_unit'),
    path('restore/<int:snapshot_id>/', views.restore_snapshot, name='restore_snapshot'),
]