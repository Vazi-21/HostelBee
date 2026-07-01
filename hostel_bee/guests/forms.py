from django import forms
from .models import Guest
from datetime import date

class GuestForm(forms.ModelForm):
    class Meta:
        model = Guest
        fields = ['full_name', 'birthday', 'gender', 'status']
        widgets = {
            'birthday': forms.DateInput(attrs={'type': 'date'}),
        }
        labels = {
            'full_name': 'ФИО',
            'birthday': 'Дата рождения',
            'gender': 'Пол',
            'status': 'Статус',
        }

    def clean_birthday(self):
        birthday = self.cleaned_data.get('birthday')
        if birthday and birthday >= date.today():
            raise forms.ValidationError('Дата рождения должна быть в прошлом.')
        return birthday