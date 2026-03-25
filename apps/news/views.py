from django.shortcuts import render
from rest_framework import viewsets
from .models import HeaderFooterSettings, MenuNavigation, News
from .serializers import HeaderFooterSettingsSerializer, MenuNavigationSerializer, NewsSerializer

class HeaderFooterSettingsViewset(viewsets.ModelViewSet):
    queryset = HeaderFooterSettings.objects.all()
    serializer_class = HeaderFooterSettingsSerializer
    
class MenuNavigationViewSet(viewsets.ModelViewSet):
    queryset = MenuNavigation.objects.filter(is_active=True)
    serializer_class = MenuNavigationSerializer
    
class NewsViewSet(viewsets.ModelViewSet):
    queryset = News.objects.filter(is_published=True)
    serializer_class = NewsSerializer