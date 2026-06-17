from django.urls import path

from rest_framework.routers import DefaultRouter

from . import views

urlpatterns = [
    path("", views.SubscribeView.as_view()),
    path("api/confirm/<uuid:uuid>/", views.ConfirmAPI.as_view()),
    path("api/tree", views.TreeAPI.as_view()),
    path("api/stats/<scholar_year>/", views.StatsAPI.as_view()),
    path("pdf/<uuid:uuid>/<str:matricule>", views.SubscribePDFView.as_view()),
]

router = DefaultRouter()
router.register(r"api/address", views.AddressViewSet)
router.register(r"api/person", views.PersonViewSet)
router.register(r"api/studentinfo", views.StudentInfoViewSet)
router.register(r"api/lastschool", views.LastSchoolViewSet)
router.register(r"api/year", views.YearViewSet)
router.register(r"api/form", views.FormViewSet)
router.register(r"api/channel", views.ChannelViewSet)
router.register(r"api/option", views.OptionViewSet)
router.register(r"api/option_by_year", views.OptionByYearViewSet)
router.register(r"api/subscription", views.SubscriptionViewSet)
router.register(
    r"api/subscriptionremote", views.SubscriptionRemoteViewSet, basename="subscription_remote"
)
router.register(r"api/pastyear", views.PastYearViewSet)
router.register(r"api/otherchild", views.OtherChildViewSet)
router.register(r"api/country", views.CountryViewSet)
router.register(r"api/locality", views.LocalityViewSet)
router.register(r"api/additional_option", views.AdditionalOptionViewSet)

urlpatterns += router.urls
