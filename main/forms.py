from django import forms
from .models import Mahsulot


class MahsulotForm(forms.ModelForm):
    class Meta:
        model = Mahsulot
        # Vazifa shartiga ko'ra qoshilgan_sana bu yerga yozilmaydi
        fields = ['nomi', 'narx', 'kategoriya', 'soni', 'faol', 'tavsif']

        # Widgets yordamida Bootstrap klasslarini ulaymiz
        widgets = {
            'nomi': forms.TextInput(attrs={'class': 'form-control'}),
            'narx': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'kategoriya': forms.Select(attrs={'class': 'form-select'}),
            'soni': forms.NumberInput(attrs={'class': 'form-control'}),
            'faol': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'tavsif': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

    # Custom validatsiya: Narx 0 dan katta bo'lishi shart
    def clean_narx(self):
        narx = self.cleaned_data.get('narx')
        if narx is not None and narx <= 0:
            raise forms.ValidationError("Narx albatta 0 dan katta bo'lishi kerak!")
        return narx

    # Custom validatsiya: Agar faol=True bo'lsa, soni 0 bo'lmasligi kerak
    def clean(self):
        cleaned_data = super().clean()
        faol = cleaned_data.get('faol')
        soni = cleaned_data.get('soni')

        if faol is True and soni == 0:
            raise forms.ValidationError("Sotuvda faol bo'lgan mahsulotning soni omborda 0 ta bo'lishi mumkin emas!")
        return cleaned_data