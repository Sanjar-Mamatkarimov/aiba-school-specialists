from django.contrib import admin
from .models import Specialist

class SpecialistAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'name', 'description')
    search_fields = ('title', 'name')
admin.site.register(Specialist, SpecialistAdmin)

