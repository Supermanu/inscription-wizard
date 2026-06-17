from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import AnonymousUser
from django.db.models import Q
from django.core.exceptions import ObjectDoesNotExist

from django_filters.rest_framework import DjangoFilterBackend

from rest_framework.views import APIView
from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser
from rest_framework.pagination import PageNumberPagination
from rest_framework import filters

from .serializers import ResubscriptionSerializer
from .models import ResubscriptionModel


class ResubscribeView(
    LoginRequiredMixin,
    TemplateView
):
    template_name = "resubscribe/index.html"

    def get_context_data(self, **kwargs) -> object:
        context = super().get_context_data()
        return context


class ResubscriptionAPI(APIView):
    def get_resubscribe_model(self, student, email):
        if not email:
            return None
        try:
            resubscribe_model = ResubscriptionModel.objects.get(
                Q(email_father=email, student_id=student)
                | Q(email_mother=email, student_id=student)
                | Q(email_resp=email, student_id=student)
                | Q(random_key=email, student_id=student)
            )
        except ObjectDoesNotExist:
            return None

        return resubscribe_model

    def get(self, request, student, email, format=None):
        resubscribe_model = self.get_resubscribe_model(student, email)
        if not resubscribe_model:
            return Response(status=404)

        data = ResubscriptionSerializer(resubscribe_model).data
        return Response(data)

    def patch(self, request, student, email, format=None):
        if type(request.user) == AnonymousUser:
            return Response(status=400)

        resubscribe_model = self.get_resubscribe_model(student, email)
        serializer = ResubscriptionSerializer(resubscribe_model, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(status=200)
        return Response(status=400)


class StandardResultsSetPagination(PageNumberPagination):
    page_size = 1500
    page_size_query_param = 'page_size'
    max_page_size = 2000


class ResubscribeRemoteViewSet(ReadOnlyModelViewSet):
    queryset = ResubscriptionModel.objects.all()
    serializer_class = ResubscriptionSerializer
    permission_classes = [IsAdminUser]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ["student_id", "next_option"]
    search_fields = [
        "last_name", "first_name", "current_classe"
    ]
    pagination_class = StandardResultsSetPagination
