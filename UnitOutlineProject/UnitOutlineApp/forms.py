from django import forms
from .models import Unit, AssessmentTask
from django.forms import inlineformset_factory

class UnitForm(forms.ModelForm):
    class Meta:
        model = Unit
        fields = ['UnitCode', 'UnitName', 'Description']

class TaskForm(forms.ModelForm):
    class Meta:
        model = AssessmentTask
        fields = ['TaskName', 'DueDate', 'Weight']

TaskFormSet = inlineformset_factory(
    Unit, 
    AssessmentTask,
    fields=['TaskName', 'DueDate', 'Weight'],
    extra=2,
    can_delete=True
)