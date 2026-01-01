from django.views.generic import CreateView
from django.urls import reverse_lazy
from app1.models import Student
from django.views.generic import ListView
from django.views.generic import UpdateView
from django.views.generic import DeleteView



class StudentCreateView(CreateView):
    model = Student
    template_name = 'create.html'
    fields = ['first_name', 'age', 'mark', 'email', 'image']
    success_url = reverse_lazy('read')




class StudentListView(ListView):
    model = Student
    template_name = 'read.html'
    context_object_name = 's'



class StudentUpdateView(UpdateView):
    model = Student
    template_name = 'update.html'
    fields = ['first_name', 'age', 'mark', 'email', 'image']
    success_url = reverse_lazy('read')




class StudentDeleteView(DeleteView):
    model = Student
    template_name = 'delete.html'   # confirmation page
    success_url = reverse_lazy('read')








