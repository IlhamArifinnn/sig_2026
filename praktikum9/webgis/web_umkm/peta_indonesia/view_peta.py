from django.shortcuts import render


def petasatu(request):
    return render(request, 'peta_indonesia/petasatu.html')


def petadua(request):
    return render(request, 'peta_indonesia/petadua.html')


def peta_provinsi(request):
    return render(request, 'peta_indonesia/peta_provinsi.html')


def petani_jawa(request):
    return render(request, 'peta_indonesia/petani_jawa.html')
