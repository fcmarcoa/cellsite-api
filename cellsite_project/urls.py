from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from cellsite_app.views import CellSiteViewSet, AlarmViewSet
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework.permissions import AllowAny

schema_view = get_schema_view(
    openapi.Info(
        title="Cell Site API",
        default_version="v1",
        description="API for managing RF cell sites and alarms",
    ),
    public=True,
    permission_classes=(AllowAny,),
)

router = routers.DefaultRouter()
router.register(r"sites", CellSiteViewSet)
router.register(r"alarms", AlarmViewSet)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
    path("swagger/", schema_view.with_ui("swagger", cache_timeout=0), name="schema-swagger-ui"),
]
