from .models import Reclama
from django import forms


class ProductForm(forms.ModelForm):
    class Meta:
        model =  Reclama
        fields = ['product_name', 'price', 'phone_num', 'description', 'product_type',
                  'image']