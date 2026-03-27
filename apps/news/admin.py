from django.contrib import admin
from .models import HeaderFooterSettings, MenuNavigation, News

admin.site.register(HeaderFooterSettings)
admin.site.register(MenuNavigation)
admin.site.register(News)