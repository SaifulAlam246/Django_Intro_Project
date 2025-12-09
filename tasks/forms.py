from django import forms
from tasks.models import *

# Ager Jamanar form

# class TaskForm(forms.Form):
#       title=forms.CharField(max_length=250,label='task title')
#       description=forms.CharField(widget=forms.Textarea,label='task description')
#       due_date=forms.DateField(widget=forms.SelectDateWidget,label='due date')
#       assigned_to=forms.MultipleChoiceField(widget=forms.CheckboxSelectMultiple)

#       def __init__(self,*args, **kwargs):
#             employees=kwargs.pop("employees",[])
#             super().__init__(*args,**kwargs)
#             self.fields['assigned_to'].choices=[
#                   (emp.id,emp.name) for emp in employees]

class FormMixin:
      """Mixing to Apply style to form field.  mane same style dite chaile eta use korbo.""" 
     
      default_classes='border border-gray-300 rounded-md shadow-sm'
     
      def apply_styled_widgets(self):
            for field_name,field in self.fields.items():
                  # Jodi feild er widget TextInput hy taile same style dibe.
                  if isinstance(field.widget,forms.TextInput): 
                        field.widget.attrs.update({
                              'class':self.default_classes,
                              'placeholder':f'Enter {field.label.lower()}'
                        })


# djago model form
class TaskModelForm(FormMixin,forms.ModelForm):
      class Meta:
            model=Task
            fields=['title','description','due_date','assigned_to']
            

            widgets={
                  # 'title':forms.TextInput(attrs={
                  #       'class': 'border border-gray-300 rounded-md shadow-sm '
                  # }),
                  # 'description':forms.TextInput(attrs={
                  #       'class': 'border m-5 p-2 border-gray-300 rounded-md shadow-sm '
                  # }),
                  'due_date':forms.SelectDateWidget(attrs={
                        'class': 'border bg-purple-500 border-gray-300 rounded-md shadow-sm '
                  }),
                  'assigned_to':forms.CheckboxSelectMultiple
            }
      
      # widget use mixin
      def __init__(self,*args,**kargs):
            super().__init__(*args,**kargs)
            self.apply_styled_widgets()
            # this is module-6