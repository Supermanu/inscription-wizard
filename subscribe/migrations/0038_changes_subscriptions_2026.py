
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('subscribe', '0037_alter_subscriptionmodel_from_user'),
    ]

    operations = [
        migrations.AddField(
            model_name='studentinfomodel',
            name='validity_id',
            field=models.CharField(blank=True, max_length=20, verbose_name="Date de validité de la carte d'identité"),
        ),
        migrations.AddField(
            model_name='subscriptionmodel',
            name='fle_needed',
            field=models.BooleanField(default=False, verbose_name="L'élève a-t-il besoin de FLE"),
        ),
    ]
