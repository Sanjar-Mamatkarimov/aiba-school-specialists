from modeltranslation.translator import register, TranslationOptions
from .models import HeaderFooterSettings, MenuNavigation, News

@register(HeaderFooterSettings)
class HeaderFooterTranslationOptions(TranslationOptions):
    fields = ('working_hours', 'address')


@register(MenuNavigation)
class MenuNavigationTranslationOptions(TranslationOptions):
    fields = ('name', 'url') 
    
@register(News)
class NewsTranslationOptions(TranslationOptions):
    fields = ('title', 'description') 