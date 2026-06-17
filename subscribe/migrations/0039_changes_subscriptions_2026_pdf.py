from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('subscribe', '0038_changes_subscriptions_2026'),
    ]

    operations = [
        migrations.AlterField(
            model_name='studentinfomodel',
            name='validity_id',
            field=models.DateField(verbose_name='Date de naissance', null=True, blank=True),
        ),
        migrations.AddField(
            model_name='PersonModel',
            name='birth_date',
            field=models.DateField(verbose_name='Date de naissance', null=True, blank=True),
        ),
        migrations.AddField(
            model_name='PersonModel',
            name='birth_place',
            field=models.CharField(max_length=100, verbose_name='Lieu de naissance', null=True, blank=True),
        )
    ]
