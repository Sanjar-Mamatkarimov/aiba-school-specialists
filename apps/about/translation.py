from modeltranslation.translator import translator, TranslationOptions
from .models import About, Teacher, Document, Infrastructure, Resource, Vacancy


class AboutTranslationOptions(TranslationOptions):
    fields = ('history_text', 'mission_text', 'director_speech')


class TeacherTranslationOptions(TranslationOptions):
    fields = ('name', 'position', 'bio')


class DocumentTranslationOptions(TranslationOptions):
    fields = ('title',)


class InfrastructureTranslationOptions(TranslationOptions):
    fields = ('title', 'description')


class ResourceTranslationOptions(TranslationOptions):
    fields = ('title',)


class VacancyTranslationOptions(TranslationOptions):
    fields = ('title', 'description')


translator.register(About, AboutTranslationOptions)
translator.register(Teacher, TeacherTranslationOptions)
translator.register(Document, DocumentTranslationOptions)
translator.register(Infrastructure, InfrastructureTranslationOptions)
translator.register(Resource, ResourceTranslationOptions)
translator.register(Vacancy, VacancyTranslationOptions)