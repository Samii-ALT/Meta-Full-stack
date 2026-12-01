from django import forms

Shifts = [
    ("1", "Morning"),
    ("2", "Afternoon"),
    ("3", "Evening"),
]

class InputForm(forms.Form):
    First_name = forms.CharField(max_length=200)
    Last_name = forms.CharField(max_length=200)
    Shift = forms.ChoiceField(choices=Shifts)
    Time = forms.TimeField()
    