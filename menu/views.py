from django.shortcuts import get_object_or_404, render
from django.views.generic import ListView

from .models import Taom


# 3-topshiriq: barcha taomlarni funksiya orqali chiqarish.
def taom_list(request):
    taomlar = Taom.objects.all()
    return render(request, 'menu/taom_list.html', {
        'taomlar': taomlar,
        'view_turi': 'Function-based view (FBV)',
    })


# 5-topshiriq: ayni ro'yxatni ListView orqali chiqarish.
class TaomListView(ListView):
    model = Taom
    template_name = 'menu/taom_list.html'
    context_object_name = 'taomlar'
    extra_context = {'view_turi': 'Class-based view (CBV)'}


# URL ichidagi id orqali bitta taomni topish.
def taom_detail(request, id):
    taom = get_object_or_404(Taom, pk=id)
    return render(request, 'menu/taom_detail.html', {'taom': taom})
