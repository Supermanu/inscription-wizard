import uuid

from django.db import models
from django.utils.translation import gettext as _


class CountryModel(models.Model):
    country = models.CharField(_("Pays"), max_length=100)
    acronym = models.CharField(_("Acronyme"), max_length=5)

    def __str__(self):
        return self.country


class LocalityModel(models.Model):
    locality = models.CharField(_("Localité"), max_length=200)
    municipality = models.CharField(_("Commune"), max_length=200)
    postal_code = models.PositiveIntegerField(_("Code postal"))

    def area(self):
        if self.postal_code >= 1000 and self.postal_code <= 1299:
            return "BXL"

        if self.postal_code >= 1300 and self.postal_code <= 1499:
            return "WAL"

        if self.postal_code >= 1500 and self.postal_code <= 3999:
            return "FLA"

        if self.postal_code >= 4000 and self.postal_code <= 7999:
            return "WAL"

        if self.postal_code >= 8000 and self.postal_code <= 9999:
            return "FLA"


class AddressModel(models.Model):
    street = models.CharField(_("Rue"), max_length=100)
    street_number = models.CharField(_("Numéro"), max_length=50)
    box_number = models.CharField(_("Boîte"), max_length=10, blank=True)
    postal_code = models.PositiveIntegerField(_("Code postal"))
    locality = models.CharField(_("Localité"), max_length=100)
    municipality = models.CharField(_("Commune"), max_length=100)

    def __str__(self):
        return f"{self.street} {self.street_number} – {self.postal_code} {self.municipality}"

    def area(self):
        if self.postal_code >= 1000 and self.postal_code <= 1299:
            return "BXL"

        if self.postal_code >= 1300 and self.postal_code <= 1499:
            return "WAL"

        if self.postal_code >= 1500 and self.postal_code <= 3999:
            return "FLA"

        if self.postal_code >= 4000 and self.postal_code <= 7999:
            return "WAL"

        if self.postal_code >= 8000 and self.postal_code <= 9999:
            return "FLA"


class PersonModel(models.Model):
    last_name = models.CharField(_("Nom"), max_length=100)
    first_name = models.CharField(_("Prénom"), max_length=100)
    address = models.ForeignKey(AddressModel, verbose_name=_("Adresse"), on_delete=models.CASCADE)
    nationality = models.CharField(_("Nationalité"), max_length=50)
    phone_home = models.CharField(_("Téléphone domicile"), max_length=20, blank=True)
    phone_work = models.CharField(_("Téléphone travail"), max_length=20, blank=True)
    mobile_phone = models.CharField(_("GSM"), max_length=20, blank=True)
    email = models.EmailField(_("Courriel"), max_length=254, blank=True)
    is_responsible = models.BooleanField(_("Est responsable ?"), default=False)
    birth_date = models.DateField(_("Date de naissance"), auto_now=False, auto_now_add=False, null=True, blank=True)
    birth_place = models.CharField(_("Lieu de naissance"), max_length=100, null=True, blank=True)

    def __str__(self):
        return f"{self.last_name} {self.first_name}"


class StudentInfoModel(models.Model):
    gender = models.CharField(_("Genre"), max_length=15, default="Homme")
    birth_place = models.CharField(_("Lieu de naissance"), max_length=100)
    birth_country = models.CharField(_("Pays de naissance"), max_length=100, blank=True)
    birth_country_obj = models.ForeignKey(
        CountryModel, verbose_name=_("Pays de naissance"), on_delete=models.CASCADE, default=20
    )
    birth_date = models.DateField(_("Date de naissance"), auto_now=False, auto_now_add=False)
    identity_id = models.CharField(_("N° de carte d'identité"), max_length=20, blank=True)
    national_id = models.CharField(_("N° national"), max_length=20, blank=True)
    validity_id = models.DateField(_("Date de naissance"), auto_now=False, auto_now_add=False, null=True, blank=True)
    other_id_document = models.CharField(
        _("Document d'identité en attente"), max_length=200, blank=True, default=""
    )

    def __str__(self):
        return str(self.birth_date)


class LastSchoolModel(models.Model):
    name = models.CharField(_("name"), max_length=100)
    address = models.ForeignKey(
        AddressModel, verbose_name=_("Adresse"), on_delete=models.CASCADE, null=True, blank=True
    )
    foreign_school = models.BooleanField(default=False)
    excluded = models.BooleanField(_("Exclu de l'école ?"))

    def __str__(self):
        return self.name


class YearModel(models.Model):
    year = models.CharField(_("Année"), max_length=15)

    def __str__(self):
        return self.year


class FormModel(models.Model):
    form = models.CharField(_("Forme"), max_length=50)

    def __str__(self):
        return self.form


class ChannelModel(models.Model):
    channel = models.CharField(_("Filière"), max_length=50)

    def __str__(self):
        return self.channel


class OptionModel(models.Model):
    year = models.ForeignKey(YearModel, verbose_name=_("Année"), on_delete=models.CASCADE)
    form = models.ForeignKey(
        FormModel, verbose_name=_("Forme"), on_delete=models.CASCADE, null=True, blank=True
    )
    channel = models.ForeignKey(
        ChannelModel, verbose_name=_("Filière"), on_delete=models.CASCADE, null=True, blank=True
    )
    option = models.CharField(_("Option"), max_length=80)
    classe = models.CharField(_("Classe par défaut"), max_length=5, blank=True)
    orientation = models.CharField(_("Orientation"), max_length=200, blank=True)

    def __str__(self):
        return f"{self.year} {self.form}{self.channel} {self.orientation} {self.option}"


class AdditionalOptionModel(models.Model):
    study_year = models.CharField(_("Année d'étude"), max_length=10)
    option = models.ManyToManyField(OptionModel)
    additional_option = models.CharField(_("Nom de l'option"), max_length=100)


class OptionByYearModel(models.Model):
    option = models.ForeignKey(OptionModel, on_delete=models.CASCADE)
    study_year = models.CharField(_("Année d'étude"), max_length=10)
    max_students = models.PositiveIntegerField(_("Nombre maximum d'élève dans l'option"))

    def __str__(self):
        return f"{self.study_year} {str(self.option)} ({self.max_students})"


class SubscriptionModel(models.Model):
    uuid = models.UUIDField(_("Identifiant de l'inscription"), primary_key=True, default=uuid.uuid4)
    student = models.OneToOneField(
        PersonModel, verbose_name=_("Élève"), on_delete=models.CASCADE, null=True, blank=True
    )
    student_info = models.OneToOneField(
        StudentInfoModel,
        verbose_name=_("Élève info supplémentaire"),
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )
    student_dn = models.CharField(_("Info carte ID élève"), max_length=200, blank=True)
    responsible_dn = models.CharField(_("Info carte ID responsable"), max_length=200, blank=True)
    last_school = models.OneToOneField(
        LastSchoolModel,
        verbose_name=_("Dernière école"),
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )
    has_father = models.BooleanField(_("L'élève va-t-il encoder le père ?"), default=True)
    father = models.ForeignKey(
        PersonModel,
        verbose_name=_("Père"),
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="father",
    )
    has_mother = models.BooleanField(_("L'élève va-t-il encoder la mère ?"), default=True)
    mother = models.ForeignKey(
        PersonModel,
        verbose_name=_("Mère"),
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="mother",
    )
    responsible = models.CharField(_("Lien de parenté"), max_length=80, blank=True)
    other_responsible = models.ForeignKey(
        PersonModel,
        verbose_name=_("Autre responsable"),
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="other_responsible",
    )
    has_brotherhood = models.BooleanField(
        _("L'élève va-t-il encoder des frères et sœur ?"), default=True
    )
    scholar_year = models.CharField(
        "Année scolaire",
        max_length=9,
        blank=True,
    )
    study_year = models.CharField(
        _("Année d'étude"),
        max_length=10,
        blank=True,
    )
    study_option = models.ForeignKey(
        OptionModel,
        verbose_name=_("Option choisie"),
        on_delete=models.CASCADE,
        blank=True,
        null=True,
    )
    additional_option = models.ForeignKey(
        AdditionalOptionModel,
        verbose_name=_("Autre option"),
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
    )
    general_comment = models.TextField(_("Remarques générales"), blank=True)
    insurance_name = models.CharField(_("Mutuelle"), max_length=80, blank=True)
    insurance_tenure = models.CharField(_("Mutuelle : titulaire"), max_length=100, blank=True)
    insurance_membership_id = models.CharField(
        _("Mutuelle : n° d'affiliation"), blank=True, max_length=30
    )
    health_comment = models.TextField(_("Remarques médicales"), blank=True)
    speech_therapist = models.BooleanField(_("Suivi par un logopède"), default=False)
    integration = models.BooleanField(_("L'élève est en intégration"), default=False)
    learning_trouble = models.BooleanField(
        _("L'élève a-t-il un trouble de l'apprentissage"), default=False
    )
    trouble_response = models.BooleanField(
        _("L'élève a-t-il des aménagements raisonnables"), default=False
    )
    fle_needed = models.BooleanField(
        _("L'élève a-t-il besoin de FLE"), default=False
    )
    old_student = models.BooleanField(_("Ancien élève"), default=False)
    is_cpu = models.BooleanField(_("L'élève était CPU"), default=False)
    idcard_use = models.PositiveSmallIntegerField(default=1)
    from_user = models.CharField(
        _("À partir de quel utilisateur le formulaire a été ouvert"),
        default="",
        max_length=120,
        blank=True,
    )
    is_completed = models.BooleanField(default=False)
    datetime_creation = models.DateTimeField(_("Date de création"), auto_now_add=True)
    datetime_update = models.DateTimeField(_("Date de modification"), auto_now=True)
    datetime_completion = models.DateTimeField(
        _("Date de complétion"), null=True, blank=True, default=None
    )

    def foreign_language(self):
        if self.student.address.area() == "FLA":
            return True


class PastYearModel(models.Model):
    class Meta:
        ordering = ["-scholar_year"]

    CERTIFICATE_CHOICES = [
        ("A", "A"),
        ("B", "B"),
        ("C", "C"),
        ("X", "X (seconde session)"),
        ("CEB", "CEB"),
        ("NOT_CEB", "Pas de CEB"),
        ("OTHER", "Pas d'attestation"),
    ]

    subscription = models.ForeignKey(
        SubscriptionModel, verbose_name=_(""), on_delete=models.CASCADE
    )
    scholar_year = models.CharField(_("Année scolaire"), max_length=14)
    study_year = models.CharField(_("Année d'étude"), max_length=50)
    certificate = models.CharField(_("Attestation"), max_length=8, choices=CERTIFICATE_CHOICES)
    scholar_establishment = models.CharField(_("Établissement scolaire"), max_length=200)
    foreign_country = models.BooleanField(_("Année scolaire à l'étranger"), default=False)
    flamish_school = models.BooleanField(_("Année scolaire en Flandre"), default=False)

    def __str__(self):
        return f"{self.scholar_year} {self.study_year} ({self.subscription.uuid})"

    @property
    def study_year_display(self):
        if self.study_year == "PZ":
            return "Dernière année primaire"
        elif self.study_year == "P5":
            return "5ème primaire"
        elif self.study_year == "P6":
            return "6ème primaire"
        elif self.study_year == "SP":
            return "Spécialisé"
        elif self.study_year == "S1":
            return "1ère secondaire générale"
        elif self.study_year == "S1":
            return "1ère secondaire différencié"
        elif self.study_year == "S2":
            return "2ème secondaire générale"
        elif self.study_year == "S2D":
            return "2ème secondaire différencié"
        elif self.study_year == "S2C":
            return "2ème secondaire complémentaire"
        elif self.study_year == "S3":
            return "3ème secondaire générale"
        elif self.study_year == "S3TT":
            return "3ème secondaire technique de transition"
        elif self.study_year == "S3TQ":
            return "3ème secondaire technique de qualification"
        elif self.study_year == "S3P":
            return "3ème secondaire professionnelle"
        elif self.study_year == "S4TT":
            return "4ème secondaire technique de transition"
        elif self.study_year == "S4TQ":
            return "4ème secondaire technique de qualification"
        elif self.study_year == "S4P":
            return "4ème secondaire professionnelle"
        elif self.study_year == "S4":
            return "4ème secondaire générale"
        elif self.study_year == "S5":
            return "5ème secondaire générale"
        elif self.study_year == "S5TT":
            return "5ème secondaire technique de transition"
        elif self.study_year == "S5TQ":
            return "5ème secondaire technique de qualification"
        elif self.study_year == "S5P":
            return "5ème secondaire professionnelle"
        elif self.study_year == "S6":
            return "6ème secondaire générale"
        elif self.study_year == "S6TT":
            return "6ème secondaire technique de transition"
        elif self.study_year == "S6TQ":
            return "6ème secondaire technique de qualification"
        elif self.study_year == "S6P":
            return "6ème secondaire professionnelle"
        elif self.study_year == "S7":
            return "7ème secondaire"
        elif self.study_year == "AS":
            return "Année dans le supérieur"
        elif self.study_year == "DASPA":
            return "DASPA - Classe passerelle"
        elif self.study_year == "NS":
            return "Non scolarisé"
        return self.study_year


class OtherChildModel(models.Model):
    subscription = models.ForeignKey(
        SubscriptionModel, verbose_name=_(""), on_delete=models.CASCADE, null=True
    )
    first_name = models.CharField(_("Prénom"), max_length=100)
    last_name = models.CharField(_("Nom"), max_length=100, blank=True)
    student_class = models.CharField(_("Classe"), max_length=20)
    birth_date = models.DateField(_("Date de naissance"), null=True, blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.student_class})"
