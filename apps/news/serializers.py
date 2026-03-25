from rest_framework import serializers
from .models import HeaderFooterSettings, MenuNavigation, News

class HeaderFooterSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = HeaderFooterSettings
        fields = '__all__'
        
class MenuNavigationSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuNavigation
        fields = ['id', 'name', 'url']
        
class NewsSerializer(serializers.ModelSerializer):
    class Meta:
        model = News
        fields = ['id', 'title', 'description', 'image', 'news_type', 'is_published', 'created_at']
