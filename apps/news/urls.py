from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import HeaderFooterSettingsViewset, MenuNavigationViewSet, NewsViewSet

router = DefaultRouter()
router.register(r'settings', HeaderFooterSettingsViewset, basename='settings')
router.register(r'menu', MenuNavigationViewSet, basename='menu')
router.register(r'news', NewsViewSet, basename='news')

urlpatterns = [
    path('', include(router.urls))
]
