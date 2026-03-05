from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import View
from django.http import JsonResponse
from django.contrib.contenttypes.models import ContentType
from django.contrib.auth.decorators import login_required
from .filters import ComponentsForm, OtherForm
from .utils import apply_components_filters, apply_other_filters
from .models import PC, Notebook, WorkStation, Server, Computer
from user.models import BasketItem, Favorite, FavoriteItem
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from config.debug import dd
from django.urls import reverse
from django.contrib.auth.decorators import login_required


class CatalogView(View):
    template_name = 'catalog.html'

    def get(self, request):
        product_type = request.GET.get('type', 'PC')

        if product_type == 'PC':
            queryset = PC.objects.all().select_related(
                'motherboard', 'processor', 'video_card', 
                'ram', 'storage', 'cooler', 'power_supply', 'case'
            )
        elif product_type == 'Notebook':
            queryset = Notebook.objects.all().select_related(
                'processor', 'video_card', 'ram', 'storage'
            )
        elif product_type == 'WorkStation':
            queryset = WorkStation.objects.all().select_related(
                'motherboard', 'processor', 'video_card',
                'ram', 'storage', 'cooler', 'power_supply', 'case'
            )
        else:
            queryset = Server.objects.all().select_related(
                'motherboard', 'processor', 'video_card',
                'ram', 'storage', 'power_supply', 'case'
            )

        components_form = ComponentsForm(request.GET or None)
        other_form = OtherForm(request.GET or None)
        
        if components_form.is_valid():
            queryset = apply_components_filters(queryset, components_form)
        
        if other_form.is_valid():
            queryset = apply_other_filters(queryset, other_form)

        paginator = Paginator(queryset, 15)
        page_number = request.GET.get('page')
        total_count = queryset.count()

        try:
            computers = paginator.page(page_number)
        except PageNotAnInteger:
            computers = paginator.page(1)
        except EmptyPage:
            computers = paginator.page(paginator.num_pages)

        context = {
            'computers': computers,
            'form': components_form,
            'other_form': other_form,
            'total_count': total_count,
        }
        
        return render(request, self.template_name, context)



def computer_detail(request, computer_id):
    computer = get_object_or_404(Computer, id=computer_id)
    try:
        computer = PC.objects.select_related(
            'motherboard', 'processor', 'video_card', 
            'ram', 'storage', 'cooler', 'power_supply', 'case'
        ).get(id=computer_id)
    except PC.DoesNotExist:
        try:
            computer = Notebook.objects.select_related(
                'processor', 'video_card', 'ram', 'storage'
            ).get(id=computer_id)
        except Notebook.DoesNotExist:
            try:
                computer = WorkStation.objects.select_related(
                    'motherboard', 'processor', 'video_card', 
                    'ram', 'storage', 'cooler', 'power_supply', 'case'
                ).get(id=computer_id)
            except WorkStation.DoesNotExist:
                computer = Server.objects.select_related(
                    'motherboard', 'processor', 'video_card', 
                    'ram', 'storage', 'power_supply', 'case'
                ).get(id=computer_id)
    
    related_products = computer.__class__.objects.filter(
        status='available',
        is_available=True
    ).exclude(id=computer_id)[:4]
    
    context = {
        'computer': computer,
        'device_type': computer.get_device_type(),
        'related_products': related_products,
    }
    return render(request, 'detail.html', context)


class Configure(View):
    template_name = 'configure.html'

    def get(self, request):
        form = ComponentsForm(request.GET or None)
        
        context = {
            'form': form,
        }
        return render(request, self.template_name, context)
    
    def post(self, request):
        config_data = request.POST.get('config_data')
        if config_data:
            import json
            components = json.loads(config_data)
        else:
            BasketItem.create(components)

        return redirect('basket')# уже вызывает внутри себя reverse() топ 5 очень интересных фактов в 2ч ночи


@login_required
def toggle_favorite(request, computer_id):
    computer = get_object_or_404(Computer, id=computer_id)
    content_type = ContentType.objects.get_for_model(computer)
    favorite, _ = Favorite.objects.get_or_create(user=request.user)
    
    favorite_item = FavoriteItem.objects.filter(
        favorite=favorite,
        content_type=content_type,
        object_id=computer_id
    ).first()
    
    if favorite_item:
        favorite_item.delete()
    else:
        FavoriteItem.objects.create(
            favorite=favorite,
            content_type=content_type,
            object_id=computer_id
        )
    
    return redirect(reverse('catalog'))