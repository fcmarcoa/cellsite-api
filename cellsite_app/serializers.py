from rest_framework import serializers
from .models import CellSite, Alarm

class AlarmSerializer(serializers.ModelSerializer):
    class Meta:
        model = Alarm
        fields = "__all__"

class CellSiteSerializer(serializers.ModelSerializer):
    alarms = AlarmSerializer(many=True, read_only=True)

    class Meta:
        model = CellSite
        fields = "__all__"