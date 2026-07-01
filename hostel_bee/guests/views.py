from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy
from .models import Guest
from .forms import GuestForm

class GuestDetailView(DetailView):
    model = Guest
    template_name = 'guests/guest_detail.html'
    context_object_name = 'guest'

class GuestDeleteView(DeleteView):
    model = Guest
    template_name = 'guests/guest_confirm_delete.html'
    success_url = reverse_lazy('guests:guest_list')

class GuestUpdateView(UpdateView):
    model = Guest
    form_class = GuestForm
    template_name = 'guests/guest_form.html'  # используем тот же шаблон, что и для добавления
    success_url = reverse_lazy('guests:guest_list')

# 1. Просмотр списка всех гостей
class GuestListView(ListView):
    model = Guest
    template_name = 'guests/guest_list.html'
    context_object_name = 'guests'
    ordering = ['full_name']  # сортировка по ФИО по алфавиту

# 2. Форма просмотра данных ОДНОГО конкретного гостя
class GuestDetailView(DetailView):
    model = Guest
    template_name = 'guests/guest_detail.html'
    context_object_name = 'guest'

# 3. Форма добавления нового гостя
class GuestCreateView(CreateView):
    model = Guest
    fields = ['full_name', 'birthday', 'gender', 'status']  # Поля, которые будут на форме
    template_name = 'guests/guest_form.html'
    # Исправленный редирект на список гостей после успешного сохранения
    success_url = reverse_lazy('guests:guest_list')
