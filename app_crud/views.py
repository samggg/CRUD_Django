from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy   
from .models import Usuario

class UsuarioListView(ListView):
    model = Usuario
    template_name = "usuarios/usuario_list.html"
    context_object_name = 'usuarios'
    
class UsuarioCreateView(CreateView):
    model = Usuario
    template_name = "usuarios/usuarios_form.html"
    fields = ['nome', 'email']
    success_url = reverse_lazy('usuario_list')
    
class UsurioUpdateView(UpdateView):
    model = Usuario
    template_name = "usuarios/usuarios_form.html"
    fields = ['nome', 'email']
    success_url = reverse_lazy('usuario_list')
    
class UsuarioDeleteView(DeleteView):
    model = Usuario
    template_name = "usuarios/usuarios_confirm_delete.html"
    success_url = reverse_lazy('usuario_list')
    
class UsuarioDetailView(DetailView):
    model = Usuario
    template_name = "usuarios/usuario_detail.html"
    context_object_name = 'usuario'