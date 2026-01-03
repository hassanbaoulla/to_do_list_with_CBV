from django.views.generic.edit import CreateView
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import UpdateView
from django.views.generic.edit import DeleteView
from .models import TodoApp 
 

# Create your views here.
class TodoAppCreateView(CreateView):
    model = TodoApp
    fields = ['title', 'description']
    template_name = 'pages/home.html'
    success_url = '/list/'
    
class TodoAppListView(ListView):
    model = TodoApp
    template_name = 'pages/list.html'
    
class TodoAppDetailView(DetailView):
    model = TodoApp
    template_name = 'pages/detail.html'
    
class TodoAppUpdateView(UpdateView):
    model = TodoApp
    fields = ['title', 'description']
    template_name = 'pages/update.html'
    success_url = '/list/'
    
class TodoAppDeleteView(DeleteView):
    model = TodoApp
    template_name = 'pages/delete.html'
    success_url = '/list/'
