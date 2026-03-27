from django.db import models

class HeaderFooterSettings(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название школы")
    logo = models.ImageField(upload_to='settings/logo/', verbose_name="Логотип школы")
    instagram_url = models.URLField(blank=True, null=True, verbose_name="URL Instagram")
    faacebook_url = models.URLField(blank=True, null=True, verbose_name="URL Facebook")
    working_hours = models.CharField(max_length=100, verbose_name="Рабочие часы")
    address = models.CharField(max_length=100, verbose_name="Адрес школы")
    views_counter = models.PositiveIntegerField(default=0, verbose_name="Счетчик просмотров")
    map_iframe = models.TextField(blank=True, verbose_name="Код карты (iframe от Google/Yandex)")
    
    class Meta:
        verbose_name = "Настройки шапки и подвала"
        verbose_name_plural = "Настройки шапки и подвала"
        
    def __str__(self):
        return self.name

class MenuNavigation(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название меню")
    url = models.CharField(max_length=200, verbose_name="URL для навигации")
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок отображения")
    is_active = models.BooleanField(default=True, verbose_name="Активно")
    
    class Meta:
        verbose_name = "Пункт меню"
        verbose_name_plural = "Пункты меню"
        ordering = ['order']
        
    def __str__(self):
        return self.name
    

class News(models.Model):
    REGULAR = 'regular'
    IMPORTANT = 'important'

    TYPE_CHOICES = [
        (REGULAR, 'Обычная новость'),   
        (IMPORTANT, 'Важное объявление'),
    ]

    title = models.CharField(max_length=255, verbose_name="Заголовок")
    description = models.TextField(verbose_name="Описание новости")
    image = models.ImageField(upload_to='news_images/', verbose_name="Изображение")
    news_type = models.CharField(
        max_length=15, 
        choices=TYPE_CHOICES, 
        default=REGULAR, 
        verbose_name="Тип новости"
    )
    is_published = models.BooleanField(default=True, verbose_name="Опубликовано")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        verbose_name = "Новость и объявление"
        verbose_name_plural = "Новости и объявления"
        ordering = ['-created_at']

    def __str__(self):
        return self.title