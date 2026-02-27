from django.shortcuts import render, get_object_or_404
from django.views.generic import View
from .filters import ComponentsForm, OtherForm
from .utils import apply_components_filters, apply_other_filters
from .models import PC, Notebook, WorkStation, Server, Computer


class CatalogView(View):
    template_name = 'catalog.html'

    def get(self, request):
        queryset = PC.objects.all().select_related(
            'motherboard', 'processor', 'video_card', 
            'ram', 'storage', 'cooler', 'power_supply', 'case'
        )

        components_form = ComponentsForm(request.GET or None)
        other_form = OtherForm(request.GET or None)
        
        if components_form.is_valid():
            queryset = apply_components_filters(queryset, components_form)
        
        if other_form.is_valid():
            queryset = apply_other_filters(queryset, other_form)

        context = {
            'computers': queryset,
            'form': components_form,
            'other_form': other_form,
        }
        
        return render(request, self.template_name, context)


def computer_detail(request, computer_id):
    computer = get_object_or_404(Computer, id=computer_id)
    
    context = {
        'computer': computer,
        'device_type': computer.get_device_type(),
    }
    return render(request, 'products/detail.html', context)


class Configure(View):
    template_name = 'configure.html'

    def get(self, request):
        queryset = PC.objects.all().select_related(
            'motherboard', 'processor', 'video_card', 
            'ram', 'storage', 'cooler', 'power_supply', 'case'
        )

        form = ComponentsForm(request.GET or None)
        
        if form.is_valid():
            queryset = apply_components_filters(queryset, form)

        context = {
            'computers': queryset,
            'form': form,
        }
        
        return render(request, self.template_name, context)
            