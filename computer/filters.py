from django import forms
from components.models import (
    Motherboard, Processor, RAM, VideoCard, 
    Cooler, PowerSupply, Case, Storage
)
from .utils import (
    get_compatible_processors, get_compatible_ram,
    get_compatible_coolers, get_compatible_video_cards,
    get_compatible_power_supply, get_compatible_cases,
    get_compatible_storage
)

class OtherForm(forms.Form):
    min_price = forms.DecimalField(
        label='Цена от',
        required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Минимальная цена'})
    )
    max_price = forms.DecimalField(
        label='Цена до',
        required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Максимальная цена'})
    )
    search = forms.CharField(
        label='Поиск',
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Поиск по названию'})
    )
    sort_by = forms.ChoiceField(
        label='Сортировка',
        required=False,
        choices=[
            ('-price', 'По убыванию цены'),
            ('price', 'По возрастанию цены'),
            ('-created_at', 'По дате создания'),
            ('name', 'По названию'),
        ],
        widget=forms.Select(attrs={'class': 'form-control'})
    )

class ComponentsForm(forms.Form):
    video_card = forms.ModelChoiceField(
        queryset=VideoCard.objects.all(),
        empty_label='Любая видеокарта',
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=False
    )
    motherboard = forms.ModelChoiceField(
        queryset=Motherboard.objects.all(),
        empty_label='Любая материнская плата',
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=False
    )
    processor = forms.ModelChoiceField(
        queryset=Processor.objects.all(),
        empty_label='Любой процессор',
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=False
    )
    ram = forms.ModelChoiceField(
        queryset=RAM.objects.all(),
        empty_label='Любая память',
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=False
    )
    storage = forms.ModelChoiceField(
        queryset=Storage.objects.all(),
        empty_label='Любое хранилище',
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=False
    )
    cooler = forms.ModelChoiceField(
        queryset=Cooler.objects.all(),
        empty_label='Любой кулер',
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=False
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        data = self.data if self.data else self.initial
        
        motherboard_id = data.get('motherboard')
        processor_id = data.get('processor')
        case_id = data.get('case')
        power_supply_id = data.get('power_supply')
        
        motherboard = None
        processor = None
        case = None
        power_supply = None
        
        if motherboard_id:
            try:
                motherboard = Motherboard.objects.get(pk=motherboard_id)
            except Motherboard.DoesNotExist:
                pass
        
        if processor_id:
            try:
                processor = Processor.objects.get(pk=processor_id)
            except Processor.DoesNotExist:
                pass
        
        if case_id:
            try:
                case = Case.objects.get(pk=case_id)
            except Case.DoesNotExist:
                pass
        
        if power_supply_id:
            try:
                power_supply = PowerSupply.objects.get(pk=power_supply_id)
            except PowerSupply.DoesNotExist:
                pass
        
        if motherboard:
            self.fields['processor'].queryset = get_compatible_processors(motherboard)
            self.fields['ram'].queryset = get_compatible_ram(motherboard)
            self.fields['storage'].queryset = get_compatible_storage(motherboard)
        
        if processor:
            self.fields['cooler'].queryset = get_compatible_coolers(processor, case)
        
        if case:
            self.fields['video_card'].queryset = get_compatible_video_cards(case, power_supply)
        
        if power_supply:
            self.fields['video_card'].queryset = get_compatible_video_cards(case, power_supply)

# class GamesForm(forms.Form):
#     game = forms.CharField()
