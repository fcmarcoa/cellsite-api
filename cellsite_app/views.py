from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.http import JsonResponse
from functools import wraps

from .models import CellSite, Alarm
from .serializers import CellSiteSerializer, AlarmSerializer

# Custom decorator for API key auth
def require_api_key(view_func):
    @wraps(view_func)
    def wrapper(self, request, *args, **kwargs):
        api_key = request.headers.get("X-API-KEY")
        if api_key != "SECRET123":
            return JsonResponse({"error": "Unauthorized"}, status=401)
        return view_func(self, request, *args, **kwargs)
    return wrapper


class CellSiteViewSet(viewsets.ModelViewSet):
    queryset = CellSite.objects.all()
    serializer_class = CellSiteSerializer


class AlarmViewSet(viewsets.ModelViewSet):
    queryset = Alarm.objects.all()
    serializer_class = AlarmSerializer

    @action(detail=False, methods=["post"])
    @require_api_key
    def secure_create(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
