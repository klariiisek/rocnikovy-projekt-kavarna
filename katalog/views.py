from django.http import Http404
from django.shortcuts import render, get_object_or_404
from .models import Kavarna, Napoj, NealkoNapoj, Barista, Objednavka


def index(request):
    """Úvodní stránka s informacemi o jedné kavárně"""
    kavarna = Kavarna.objects.first()
    context = {
        'kavarna': kavarna,
        'pocet_kavaren': 1 if kavarna else 0,
        'pocet_napoju': Napoj.objects.count(),
        'pocet_nealko': NealkoNapoj.objects.count(),
        'pocet_baristu': Barista.objects.count(),
        'pocet_objednavek': Objednavka.objects.count(),
    }
    return render(request, 'katalog/index.html', context)


def detail_kavarny(request):
    """Stránka s informacemi o jedné konkrétní kavárně"""
    kavarna = Kavarna.objects.first()
    if not kavarna:
        raise Http404('Kavárna nebyla nalezena')
    napoje = kavarna.napoje.all()
    baristy = kavarna.baristy.all()
    context = {
        'kavarna': kavarna,
        'napoje': napoje,
        'baristy': baristy,
    }
    return render(request, 'katalog/detail_kavarny.html', context)


def seznam_napoju(request):
    """Stránka s výpisem všech nápojů"""
    napoje = Napoj.objects.all().select_related('kavarna')
    context = {
        'napoje': napoje,
        'nadpis': 'Všechny nápoje'
    }
    return render(request, 'katalog/seznam_napoju.html', context)


def seznam_nealka(request):
    """Stránka s výpisem všech nealkoholických nápojů"""
    nealko_napoje = NealkoNapoj.objects.all().select_related('kavarna')
    context = {
        'nealko_napoje': nealko_napoje,
        'nadpis': 'Nealko nápoje'
    }
    return render(request, 'katalog/seznam_nealka.html', context)


def detail_nealka(request, pk):
    """Detailní stránka jednoho nealko nápoje"""
    nealko = get_object_or_404(NealkoNapoj, pk=pk)
    context = {
        'nealko': nealko,
    }
    return render(request, 'katalog/detail_nealka.html', context)


def detail_napoje(request, pk):
    """Detailní stránka jednoho nápoje"""
    napoj = get_object_or_404(Napoj, pk=pk)
    objednavky = napoj.objednavky.all()
    context = {
        'napoj': napoj,
        'objednavky': objednavky,
    }
    return render(request, 'katalog/detail_napoje.html', context)


def seznam_baristů(request):
    """Stránka s výpisem všech baristů"""
    baristy = Barista.objects.all().select_related('kavarna')
    context = {
        'baristy': baristy,
        'nadpis': 'Naši baristé'
    }
    return render(request, 'katalog/seznam_baristů.html', context)


def detail_baristy(request, pk):
    """Detailní stránka jednoho baristy"""
    barista = get_object_or_404(Barista, pk=pk)
    objednavky = barista.objednavky.all()
    context = {
        'barista': barista,
        'objednavky': objednavky,
    }
    return render(request, 'katalog/detail_baristy.html', context)
