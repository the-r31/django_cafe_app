from django.urls import path

from .views import TaomListView, taom_detail, taom_list

app_name = 'menu'

urlpatterns = [
    # Oddiy URL: /menu/
    path('', taom_list, name='index'),
    path('fbv/', taom_list, name='taom_list_fbv'),
    path('cbv/', TaomListView.as_view(), name='taom_list_cbv'),
    # Dinamik URL: /menu/1/, /menu/2/ va hokazo.
    path('<int:id>/', taom_detail, name='taom_detail'),
]
