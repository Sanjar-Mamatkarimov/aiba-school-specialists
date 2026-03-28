from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register('about', AboutViewSet)
router.register('teachers', TeacherViewSet)
router.register('documents', DocumentViewSet)
router.register('infrastructure', InfrastructureViewSet)
router.register('resources', ResourceViewSet)
router.register('vacancies', VacancyViewSet)

urlpatterns = router.urls