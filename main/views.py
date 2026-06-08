from django.shortcuts import render, redirect, get_object_or_404
from .models import Mahsulot
from .forms import MahsulotForm

# READ: Ro'yxatni ko'rish
def royxat(request):
    mahsulotlar = Mahsulot.objects.all()
    return render(request, 'royxat.html', {'mahsulotlar': mahsulotlar})

# CREATE: Yangi mahsulot qo'shish
def qoshish(request):
    if request.method == 'POST':
        form = MahsulotForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('royxat')
    else:
        form = MahsulotForm()
    return render(request, 'forma.html', {'form': form, 'title': "Yangi mahsulot qo'shish"})

# UPDATE: Mahsulotni tahrirlash (instance orqali)
def tahrirlash(request, pk):
    mahsulot = get_object_or_404(Mahsulot, pk=pk)
    if request.method == 'POST':
        form = MahsulotForm(request.POST, instance=mahsulot)
        if form.is_valid():
            form.save()
            return redirect('royxat')
    else:
        form = MahsulotForm(instance=mahsulot)
    return render(request, 'forma.html', {'form': form, 'title': "Mahsulotni tahrirlash"})

# DELETE: Tasdiqlash orqali faqat POST yordamida o'chirish
def ochirish(request, pk):
    mahsulot = get_object_or_404(Mahsulot, pk=pk)
    if request.method == 'POST':
        mahsulot.delete()
        return redirect('royxat')
    return render(request, 'ochirish.html', {'mahsulot': mahsulot})