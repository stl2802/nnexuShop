from django import forms
from components.models import (
    Motherboard, Processor, RAM, VideoCard, 
    Cooler, PowerSupply, Case, Storage
)
from .utils import (
    get_compatible_processors, get_compatible_ram,
    get_compatible_coolers, get_compatible_video_cards,
    get_compatible_power_supply, get_compatible_cases,
    get_compatible_storage, get_compatible_motherboards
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
    case = forms.ModelChoiceField(
        queryset=Case.objects.all(),
        empty_label='Любой корпус',
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=False
    )
    power_supply = forms.ModelChoiceField(
        queryset=PowerSupply.objects.all(),
        empty_label='Любой БП',
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=False
    )
    video_card = forms.ModelChoiceField(
        queryset=VideoCard.objects.all(),
        empty_label='Любая видеокарта',
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=False
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        data = self.data if self.data else {}
        
        motherboard = self._get_component(Motherboard, data.get('motherboard'))
        processor = self._get_component(Processor, data.get('processor'))
        case = self._get_component(Case, data.get('case'))
        power_supply = self._get_component(PowerSupply, data.get('power_supply'))
        video_card = self._get_component(VideoCard, data.get('video_card'))
        cooler = self._get_component(Cooler, data.get('cooler'))
        
        # Фильтруем материнские платы по процессору и корпусу
        if processor or case:
            self.fields['motherboard'].queryset = get_compatible_motherboards(case, processor)
        
        # Фильтруем процессоры по материнской плате
        if motherboard:
            self.fields['processor'].queryset = get_compatible_processors(motherboard)
            self.fields['ram'].queryset = get_compatible_ram(motherboard)
            self.fields['storage'].queryset = get_compatible_storage(motherboard)
        
        # Фильтруем кулеры по процессору и корпусу
        if processor or case:
            self.fields['cooler'].queryset = get_compatible_coolers(processor, case)
        
        # Фильтруем корпуса по материнской плате, видеокарте и кулеру
        if motherboard or video_card or cooler:
            self.fields['case'].queryset = get_compatible_cases(motherboard, video_card, cooler)
        
        # Фильтруем видеокарты по корпусу и БП
        if case or power_supply:
            self.fields['video_card'].queryset = get_compatible_video_cards(case, power_supply)
        
        # Фильтруем БП по процессору и видеокарте
        if processor or video_card:
            self.fields['power_supply'].queryset = get_compatible_power_supply(processor, video_card, motherboard)
    
    def _get_component(self, model, pk):
        if pk:
            try:
                return model.objects.get(pk=pk)
            except (model.DoesNotExist, ValueError):
                pass
        return None

# class GamesForm(forms.Form):
#     game = forms.CharField()
