from rest_framework import serializers

from subscribe import models


class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.AddressModel
        fields = "__all__"


class PersonSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.PersonModel
        fields = "__all__"


class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = models.CountryModel
        fields = "__all__"


class LocalitySerializer(serializers.ModelSerializer):
    class Meta:
        model = models.LocalityModel
        fields = "__all__"


class StudentInfoSerializer(serializers.ModelSerializer):
    birth_country_obj = CountrySerializer(read_only=True)
    birth_country_obj_id = serializers.PrimaryKeyRelatedField(
        queryset=models.CountryModel.objects.all(),
        source="birth_country_obj",
    )
    class Meta:
        model = models.StudentInfoModel
        fields = "__all__"


class LastSchoolSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.LastSchoolModel
        fields = "__all__"


class YearSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.YearModel
        fields = "__all__"


class FormSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.FormModel
        fields = "__all__"


class ChannelSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.ChannelModel
        fields = "__all__"


class OptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.OptionModel
        fields = "__all__"
        depth = 1


class OptionByYearSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.OptionByYearModel
        fields = "__all__"
        depth = 2


class AdditionalOptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.AdditionalOptionModel
        fields = "__all__"


class SubscriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.SubscriptionModel
        fields = "__all__"


class SubscriptionRemoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.SubscriptionModel
        fields = "__all__"
        depth = 2


class PastYearSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.PastYearModel
        fields = "__all__"


class OtherChildSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.OtherChildModel
        fields = "__all__"
