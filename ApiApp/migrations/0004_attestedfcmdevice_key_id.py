"""Add key_id field to AttestedFCMDevice for iOS App Attest key tracking."""

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('ApiApp', '0003_attestedfcmdevice_uid'),
    ]

    operations = [
        migrations.AddField(
            model_name='attestedfcmdevice',
            name='key_id',
            field=models.TextField(
                blank=True,
                null=True,
                verbose_name='App Attest key ID (iOS)',
            ),
        ),
    ]
