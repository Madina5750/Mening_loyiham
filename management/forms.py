from django import forms
from .models import Ishchi, Material

class IshchiForm(forms.ModelForm):
    class Meta:
        model = Ishchi
        # FIELDS qismini mana bunday o'zgartiring (hamma narsani ko'rsatish uchun):
        fields = ['ism_sharif', 'lavozimi', 'kunlik_maosh'] 

class MaterialForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = ['nomi', 'miqdori', 'birligi', 'narxi']