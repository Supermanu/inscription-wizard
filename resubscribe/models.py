from django.db import models

from django.utils.translation import gettext as _

from subscribe.models import FormModel, ChannelModel, OptionModel, YearModel, AdditionalOptionModel


class ResubscriptionModel(models.Model):
    student_id = models.PositiveIntegerField(primary_key=True)
    last_name = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    current_year = models.CharField(max_length=20)
    current_form = models.CharField(max_length=20)
    current_channel = models.CharField(max_length=20)
    current_option = models.CharField(max_length=200)
    current_classe = models.CharField(max_length=10)
    next_year = models.CharField(max_length=20)
    next_option = models.ForeignKey(OptionModel, on_delete=models.CASCADE, null=True, blank=True)
    additional_option = models.ForeignKey(AdditionalOptionModel, on_delete=models.SET_NULL, null=True, blank=True)
    email_father = models.EmailField(null=True, blank=True)
    email_mother = models.EmailField(null=True, blank=True)
    email_resp = models.EmailField(null=True, blank=True)
    random_key = models.CharField(max_length=10, blank=True)
    datetime_creation = models.DateTimeField(_("Date de création"), auto_now_add=True)
    datetime_update = models.DateTimeField(_("Date de modification"), auto_now=True)
