from django.contrib import admin

from . import models

admin.site.register(models.OptionModel)
admin.site.register(models.YearModel)
admin.site.register(models.FormModel)
admin.site.register(models.ChannelModel)
admin.site.register(models.OptionByYearModel)


class SubscriptionAdmin(admin.ModelAdmin):
    list_display = [
        "student", "study_option", "idcard_use", "is_completed", "datetime_creation", "datetime_update"
    ]


admin.site.register(models.SubscriptionModel, SubscriptionAdmin)

admin.site.register(models.AddressModel)
admin.site.register(models.LastSchoolModel)
admin.site.register(models.PersonModel)
admin.site.register(models.StudentInfoModel)
admin.site.register(models.OtherChildModel)
admin.site.register(models.PastYearModel)
admin.site.register(models.AdditionalOptionModel)
