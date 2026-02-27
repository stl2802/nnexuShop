from datetime import datetime, time as time_cls, timedelta

from django.db.models import F, Q
from django.utils import timezone

from components.models import (
    Motherboard, Processor, RAM, VideoCard, 
    Cooler, PowerSupply, Case, Storage
)

def apply_date_filter(queryset, date_field, start_date, end_date):
    if start_date:
        queryset = queryset.filter(**{f'{date_field}__gte': start_date})
    if end_date:
        queryset = queryset.filter(**{f'{date_field}__lt': end_date + timedelta(days=1)})
    return queryset

def apply_price_filter(queryset, price_field, min_price, max_price):
    if min_price is not None:
        queryset = queryset.filter(**{f'{price_field}__gte': min_price})
    if max_price is not None:
        queryset = queryset.filter(**{f'{price_field}__lte': max_price})
    return queryset

def apply_search_filter(queryset, search_query):
    if search_query:
        queryset = queryset.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    return queryset

def apply_sorting(queryset, sort_by):
    if sort_by:
        if sort_by == 'price_asc':
            queryset = queryset.order_by('price')
        elif sort_by == 'price_desc':
            queryset = queryset.order_by('-price')
        elif sort_by == 'title':
            queryset = queryset.order_by('title')
        elif sort_by == 'date':
            queryset = queryset.order_by('-created_at')
    return queryset


def apply_components_filters(components, form):
    if not hasattr(form, 'cleaned_data'):
        return components

    form_data = form.cleaned_data
    q_objects = Q()

    if form_data.get('motherboard'):
        q_objects &= Q(motherboard=form_data['motherboard'])
    if form_data.get('processor'):
        q_objects &= Q(processor=form_data['processor'])
    if form_data.get('video_card'):
        q_objects &= Q(video_card=form_data['video_card'])
    if form_data.get('ram'):
        q_objects &= Q(ram=form_data['ram'])
    if form_data.get('storage'):
        q_objects &= Q(storage=form_data['storage'])
    if form_data.get('cooler'):
        q_objects &= Q(cooler=form_data['cooler'])
    if form_data.get('power_supply'):
        q_objects &= Q(power_supply=form_data['power_supply'])
    if form_data.get('case'):
        q_objects &= Q(case=form_data['case'])

    return components.filter(q_objects) if q_objects else components


def get_compatible_motherboards(case=None, processor=None):
    queryset = Motherboard.objects.all()
    
    if case:
        queryset = queryset.filter(form_factor=case.form_factor)
    
    if processor:
        queryset = queryset.filter(socket=processor.socket)
    
    return queryset


def get_compatible_cases(motherboard=None, videocard=None, cooler=None):
    queryset = Case.objects.all()
    
    if motherboard:
        queryset = queryset.filter(form_factor=motherboard.form_factor)
    
    if videocard:
        queryset = queryset.filter(max_gpu_length__gte=videocard.length)
    
    if cooler and cooler.height:
        queryset = queryset.filter(max_cooler_height__gte=cooler.height)
    
    return queryset


def get_compatible_processors(motherboard=None):
    if not motherboard:
        return Processor.objects.all()
    
    return Processor.objects.filter(socket=motherboard.socket)


def get_compatible_ram(motherboard=None):
    if not motherboard:
        return RAM.objects.all()

    return RAM.objects.filter(ram_type=motherboard.ram_type)


def get_compatible_coolers(processor=None, case=None):
    queryset = Cooler.objects.all()
    
    if processor:
        queryset = queryset.filter(compatible_sockets__icontains=processor.socket)
        queryset = queryset.filter(tdp_rating__gte=processor.tdp)
    
    if case and case.max_cooler_height:
        queryset = queryset.filter(height__lte=case.max_cooler_height)
    
    return queryset


def get_compatible_video_cards(case=None, power_supply=None):
    queryset = VideoCard.objects.all()
    
    if case and case.max_gpu_length:
        queryset = queryset.filter(length__lte=case.max_gpu_length)
    
    if power_supply:
        queryset = queryset.filter(power_consumption__lte=power_supply.wattage - 200)
    
    return queryset


def get_compatible_power_supply(processor=None, video_card=None, motherboard=None):
    queryset = PowerSupply.objects.all()
    
    min_watts = 0
    
    if processor:
        min_watts += processor.tdp
    
    if video_card:
        min_watts += video_card.power_consumption
    
    if min_watts > 0:
        min_watts += 150
        queryset = queryset.filter(wattage__gte=min_watts)
    
    return queryset


def get_compatible_storage(motherboard=None):
    queryset = Storage.objects.all()
    
    if motherboard:
        if motherboard.m2_slots > 0:
            queryset = queryset.filter(storage_type__in=['SSD_M2', 'SSD_SATA', 'HDD'])
        else:
            queryset = queryset.filter(storage_type__in=['SSD_SATA', 'HDD'])
    
    return queryset


COMPATIBILITY_METHODS = {
    'motherboard': get_compatible_motherboards,
    'processor': get_compatible_processors,
    'ram': get_compatible_ram,
    'cooler': get_compatible_coolers,
    'video_card': get_compatible_video_cards,
    'power_supply': get_compatible_power_supply,
    'case': get_compatible_cases,
    'storage': get_compatible_storage,
}

def get_compatible_components(component_type, **selected_components):
    method = COMPATIBILITY_METHODS.get(component_type)
    if not method:
        raise ValueError(f'Неизвестный тип компонента: {component_type}')
    
    return method(**selected_components)


def apply_other_filters(queryset, form):
    if not hasattr(form, 'cleaned_data'):
        return queryset
    
    form_data = form.cleaned_data
    
    # Фильтр по дате
    if form_data.get('start_date') and form_data.get('end_date'):
        queryset = apply_date_filter(
            queryset,
            'created_at',
            form_data['start_date'],
            form_data['end_date']
        )
    
    # Фильтр по цене
    if form_data.get('min_price') is not None or form_data.get('max_price') is not None:
        queryset = apply_price_filter(
            queryset,
            'price',
            form_data.get('min_price'),
            form_data.get('max_price')
        )
    
    # Поиск
    if form_data.get('search'):
        queryset = apply_search_filter(queryset, form_data['search'])
    
    # Сортировка
    if form_data.get('sort_by'):
        queryset = apply_sorting(queryset, form_data['sort_by'])
    
    return queryset