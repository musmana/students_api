from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from academy.views import StudentViewSet, CourseViewSet

router = DefaultRouter()
router.register(r"students", StudentViewSet)
router.register(r"courses", CourseViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
