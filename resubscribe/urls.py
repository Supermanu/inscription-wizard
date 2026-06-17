from django.urls import path

from rest_framework.routers import DefaultRouter

from . import views

urlpatterns = [
    path("", views.ResubscribeView.as_view()),
    path("api/<int:student>/<str:email>/", views.ResubscriptionAPI.as_view())
]

router = DefaultRouter()
router.register(r"api/resubscriberemote", views.ResubscribeRemoteViewSet)

urlpatterns += router.urls
