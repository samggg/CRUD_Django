from django.urls import path
from app_crud import views

urlpatterns = [
    path('usuarios/', views.UsuarioListView.as_view(), name='usuario_list'),
    path('usuarios/create/', views.UsuarioCreateView.as_view(), name='usuario_create'),
    path('usuarios/update/<int:pk>/editar/', views.UsurioUpdateView.as_view(), name='usuario_update'),
    path('usuarios/delete/<int:pk>/excluir/', views.UsuarioDeleteView.as_view(), name='usuario_delete'),
    path('usuarios/<int:pk>/', views.UsuarioDetailView.as_view(), name='usuario_detail'),
]
