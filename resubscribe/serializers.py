from rest_framework import serializers

from resubscribe import models


class ResubscriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.ResubscriptionModel
        fields = "__all__"
