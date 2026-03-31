from modeltranslation.translator import translator, TranslationOptions
from .models import Specialist

class SpecialistTranslationOptions(TranslationOptions):
    fields = ('title', 'name', 'description')