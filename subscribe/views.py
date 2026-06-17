from django.views.generic import TemplateView
from django.core.mail import EmailMultiAlternatives, get_connection
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.conf import settings
from django.core.exceptions import ObjectDoesNotExist
from django.contrib.auth.mixins import PermissionRequiredMixin, LoginRequiredMixin
from django.utils import timezone
from django.db.models import Count


from django_weasyprint.views import WeasyTemplateView

from django_filters.rest_framework import DjangoFilterBackend, FilterSet, DateFilter

from rest_framework.response import Response
from rest_framework.viewsets import ReadOnlyModelViewSet, ModelViewSet, GenericViewSet
from rest_framework.views import APIView
from rest_framework import mixins, filters
from rest_framework.permissions import IsAdminUser
from rest_framework.pagination import PageNumberPagination

if "resubscribe" in settings.INSTALLED_APPS:
    from resubscribe.models import ResubscriptionModel

from . import models
from . import serializers


class SubscribeView(
    # LoginRequiredMixin,
    TemplateView
):
    template_name = "subscribe/index.html"

    def get_context_data(self, **kwargs) -> object:
        context = super().get_context_data()
        return context


# Appelé par HappySchool pour générer le PDF
class SubscribePDFView(WeasyTemplateView):
    template_name = "subscribe/inscription_pdf.html"
    pdf_attachment = False

    def get_pdf_filename(self):
        return "inscription.pdf"

    def get_context_data(self, **kwargs) -> object:
        context = super().get_context_data()
        try:
            print('**** kwargs', kwargs)
            context["subscription"] = models.SubscriptionModel.objects.get(uuid=kwargs["uuid"])
            context["matricule"] = kwargs.get("matricule")
        except ObjectDoesNotExist:
            pass
        return context


class StandardResultsSetPagination(PageNumberPagination):
    page_size = 50
    page_size_query_param = "page_size"
    max_page_size = 2000


class BaseViewSet(
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    mixins.RetrieveModelMixin,
    mixins.CreateModelMixin,
    GenericViewSet,
):
    pass


class ReadOnlyBaseViewSet(ReadOnlyModelViewSet):
    pass


class AddressViewSet(BaseViewSet):
    queryset = models.AddressModel.objects.all()
    serializer_class = serializers.AddressSerializer


class PersonViewSet(BaseViewSet):
    queryset = models.PersonModel.objects.all()
    serializer_class = serializers.PersonSerializer


class StudentInfoViewSet(BaseViewSet):
    queryset = models.StudentInfoModel.objects.all()
    serializer_class = serializers.StudentInfoSerializer


class LastSchoolViewSet(BaseViewSet):
    queryset = models.LastSchoolModel.objects.all()
    serializer_class = serializers.LastSchoolSerializer


class YearViewSet(BaseViewSet):
    queryset = models.YearModel.objects.all()
    serializer_class = serializers.YearSerializer


class FormViewSet(ReadOnlyBaseViewSet):
    queryset = models.FormModel.objects.all()
    serializer_class = serializers.FormSerializer


class ChannelViewSet(ReadOnlyBaseViewSet):
    queryset = models.ChannelModel.objects.all()
    serializer_class = serializers.ChannelSerializer


class OptionViewSet(ReadOnlyBaseViewSet):
    queryset = models.OptionModel.objects.all()
    serializer_class = serializers.OptionSerializer
    filter_backends = [filters.OrderingFilter]
    ordering = ["year", "form", "channel", "option"]


class OptionByYearViewSet(ReadOnlyBaseViewSet):
    queryset = models.OptionByYearModel.objects.all()
    serializer_class = serializers.OptionByYearSerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [filters.OrderingFilter]
    ordering = ["study_year", "option__form__form", "option__channel__channel", "option__option"]


class AdditionalOptionViewSet(ReadOnlyBaseViewSet):
    queryset = models.AdditionalOptionModel.objects.all()
    serializer_class = serializers.AdditionalOptionSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["option"]


class CountryViewSet(ReadOnlyBaseViewSet):
    queryset = models.CountryModel.objects.all()
    serializer_class = serializers.CountrySerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["country"]


class LocalityViewSet(ReadOnlyBaseViewSet):
    queryset = models.LocalityModel.objects.all()
    serializer_class = serializers.LocalitySerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["postal_code", "locality", "municipality"]


# Utilisé dans la page "Année d'étude demandée" (génère les données pour afficher l'arbre des options)
class TreeAPI(APIView):

    def get(self, request, format=None):
        """
        Return the tree of options.
        """

        tree = [
            {"name": year.year, "children": []}
            for year in models.YearModel.objects.all()
            # if not year.year.startswith("1") and not year.year.startswith("2")
        ]
        for opt in models.OptionModel.objects.filter(form__isnull=False):
            if opt.year.year.startswith("1") or opt.year.year.startswith("2"):
                continue
            for year in tree:
                if year["name"] not in opt.year.year:
                    continue

                form_found = False
                for child in year["children"]:
                    if child["name"] == opt.form.form:
                        form_found = True
                        break
                if not form_found:
                    year["children"].append({"name": opt.form.form, "children": []})

        for opt in models.OptionModel.objects.filter(channel__isnull=False):
            for year in tree:
                if year["name"] not in opt.year.year:
                    continue

                for form in year["children"]:
                    if form["name"] != opt.form.form:
                        continue

                    channel_found = False
                    for child in form["children"]:
                        if child["name"] == opt.channel.channel:
                            channel_found = True
                            break

                    if not channel_found:
                        form["children"].append({"name": opt.channel.channel, "children": []})
                        break

        for opt in models.OptionModel.objects.all():
            option = {"name": opt.option, "id": opt.id}
            for year in tree:
                if year["name"] not in opt.year.year:
                    continue

                if not opt.form and not opt.channel:
                    year["children"].append(option)
                    break

                if opt.form:
                    for child_year in year["children"]:
                        if child_year["name"] != opt.form.form:
                            continue

                        if not opt.channel:
                            child_year["children"].append(option)
                            break

                        for child_form in child_year["children"]:
                            if child_form["name"] != opt.channel.channel:
                                continue

                            child_form["children"].append(option)

        return Response(tree)


class SubscriptionFilter(FilterSet):
    date_from = DateFilter(field_name="datetime_creation", lookup_expr="gte")
    date_to = DateFilter(field_name="datetime_creation", lookup_expr="lte")

    class Meta:
        model = models.SubscriptionModel
        fields = [
            "is_completed",
            "datetime_completion",
            "scholar_year",
        ]


# Utilisé lors de l'appel par HappySchool pour visualiser la liste des inscriptions
class SubscriptionRemoteViewSet(ModelViewSet):
    queryset = models.SubscriptionModel.objects.all()
    serializer_class = serializers.SubscriptionRemoteSerializer
    permission_classes = [IsAdminUser]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = SubscriptionFilter
    search_fields = [
        "student__last_name",
        "student__first_name",
        "father__last_name",
        "mother__last_name",
        "other_responsible__last_name",
    ]
    pagination_class = StandardResultsSetPagination
    ordering = ["-datetime_update"]


class SubscriptionViewSet(BaseViewSet):
    queryset = models.SubscriptionModel.objects.all()
    serializer_class = serializers.SubscriptionSerializer

    def get_responsible(self, subscription):
        if subscription.responsible == "student":
            return subscription.student
        if subscription.responsible == "father":
            return subscription.father
        if subscription.responsible == "mother":
            return subscription.mother

        return subscription.other_responsible

    def perform_update(self, serializer):
        before_is_completed = self.get_object().is_completed
        subscription = serializer.save()
        # Subscription has already been completed, no need to send email.
        if self.get_object().datetime_completion:
            return
        after_is_completed = subscription.is_completed
        if not before_is_completed and after_is_completed:
            # Send subscription confirmation.
            responsible = self.get_responsible(subscription)
            subscription.datetime_completion = timezone.now()
            subscription.save()
            headers = {"Reply-To": "inscription@idbbxl.com"}
            email = EmailMultiAlternatives(
                subject="Confirmation de la préinscription",
                to=[responsible.email],
                from_email=settings.EMAIL_FROM,
                headers=headers,
            )
            email.connection = get_connection()
            html_content = render_to_string(
                "subscribe/confirm_email.html",
                {"responsible": responsible, "subscription": subscription},
            )
            email.body = strip_tags(html_content)
            email.attach_alternative(html_content, "text/html")
            email.send()


class PastYearViewSet(ModelViewSet):
    queryset = models.PastYearModel.objects.all()
    serializer_class = serializers.PastYearSerializer

    def get_queryset(self):
        uuid = self.request.query_params.get("uuid", None)
        return super().get_queryset().filter(subscription=uuid) if uuid else super().get_queryset()

    def list(self, request, *args, **kwargs):
        uuid = self.request.query_params.get("uuid", None)
        if uuid:
            return super().list(request, args, kwargs)

        serializer = self.get_serializer(self.queryset.none(), many=True)
        return Response(serializer.data)


# Utilisé dans la page "Autres enfants à l'Institut" (accessible seulement si indique frère/soeur à l'institut)
class OtherChildViewSet(ModelViewSet):
    queryset = models.OtherChildModel.objects.all()
    serializer_class = serializers.OtherChildSerializer

    def get_queryset(self):
        uuid = self.request.query_params.get("uuid", None)
        return super().get_queryset().filter(subscription=uuid) if uuid else super().get_queryset()

    def list(self, request, *args, **kwargs):
        uuid = self.request.query_params.get("uuid", None)
        if uuid:
            return super().list(request, args, kwargs)

        serializer = self.get_serializer(self.queryset.none(), many=True)
        return Response(serializer.data)


# Utilisé pour la page 'Santé' qui sert de confirmation (envoi mail)
class ConfirmAPI(APIView):
    def post(self, request, uuid, format=None):
        if not uuid:
            return Response(status=400)

        subcription = models.SubscriptionModel.objects.get(uuid=uuid)
        if subcription.datetime_completion:
            return Response(status=201)
        responsible = self.get_responsible(subcription)
        headers = {"Reply-To": "inscription@idbbxl.com"}
        email = EmailMultiAlternatives(
            subject="Validation de la préinscription",
            to=[responsible.email],
            from_email=settings.EMAIL_FROM,
            headers=headers,
        )
        email.connection = get_connection()
        html_content = render_to_string(
            "subscribe/validation_email.html", {"subscription": subcription}
        )
        email.body = strip_tags(html_content)
        email.attach_alternative(html_content, "text/html")
        email.send()

        return Response(status=201)

    def get_responsible(self, subcription):
        if subcription.responsible == "student":
            return subcription.student
        if subcription.responsible == "father":
            return subcription.father
        if subcription.responsible == "mother":
            return subcription.mother

        return subcription.other_responsible


class StatsAPI(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request, scholar_year, format=None):
        count_sub_by_option_and_year = (
            models.SubscriptionModel.objects.filter(is_completed=True, scholar_year=scholar_year)
            .values("study_option", "study_year")
            .order_by()
            .annotate(count=Count("study_option"))
        )
        count_resub_by_option_and_year = (
            ResubscriptionModel.objects.filter(
                next_option__isnull=False,
                scholar_year=scholar_year,
            )
            .values("next_option", "next_year")
            .order_by()
            .annotate(count=Count("next_option"))
        )

        count_sub_by_option_and_year = [
            {
                "count_sub": c_s["count"],
                "year": c_s["study_year"],
                "option": models.OptionModel.objects.get(id=c_s["study_option"]),
                "uid": f"{c_s['study_option']}_{c_s['study_year']}",
            }
            for c_s in count_sub_by_option_and_year
        ]
        count_resub_by_option_and_year = [
            {
                "count_resub": c_s["count"],
                "year": c_s["next_year"],
                "option": models.OptionModel.objects.get(id=c_s["next_option"]),
                "uid": f"{c_s['next_option']}_{c_s['next_year']}",
            }
            for c_s in count_resub_by_option_and_year
        ]

        count_options = []
        for o in count_resub_by_option_and_year + count_sub_by_option_and_year:
            found = False
            for c_o in count_options:
                if o["uid"] == c_o["uid"]:
                    if "count_sub" in o:
                        c_o["count_sub"] = o["count_sub"]
                    else:
                        c_o["count_resub"] = o["count_resub"]

                    found = True
            if not found:
                try:
                    o["max_students"] = models.OptionByYearModel.objects.get(
                        option=o["option"], study_year=o["year"]
                    ).max_students
                except ObjectDoesNotExist:
                    o["max_students"] = 0
                o["form"] = o["option"].form.form[0] if o["option"].form else ""
                o["channel"] = o["option"].channel.channel[0] if o["option"].channel else ""
                o["option"] = o["option"].option
                if not "count_sub" in o:
                    o["count_sub"] = 0
                else:
                    o["count_resub"] = 0
                count_options.append(o)
        count_options.sort(key=lambda o: o["year"] + o["form"] + o["channel"])

        return Response(data=count_options)
