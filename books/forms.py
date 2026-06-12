from django import forms


class BookForm(forms.Form):
    title = forms.CharField(max_length=200)
    author = forms.CharField(max_length=200)
    price = forms.DecimalField(max_digits=8, decimal_places=2)
