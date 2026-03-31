from django.db import models

class Specialist(models.Model):
    title = models.CharField(max_length=255, verbose_name='Заголовок')
    image = models.ImageField(upload_to='specialists/', verbose_name='Фото учителя')
    name = models.CharField(max_length=255, verbose_name='Имя учителя')
    description = models.TextField(verbose_name='Описание учителя')
    
    class Meta:
        verbose_name = 'Специалист'
        verbose_name_plural = 'Специалисты'
        ordering = ['name']
        
    def __str__(self):
        return self.name