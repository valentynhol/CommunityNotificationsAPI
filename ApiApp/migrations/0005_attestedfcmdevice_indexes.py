"""Add database indexes on uid, device_id, and composite uid+registration_id."""

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('ApiApp', '0003_attestedfcmdevice_uid'),
    ]

    operations = [
        migrations.AddIndex(
            model_name='attestedfcmdevice',
            index=models.Index(fields=['uid'], name='idx_fcm_device_uid'),
        ),
        migrations.AddIndex(
            model_name='attestedfcmdevice',
            index=models.Index(fields=['device_id'], name='idx_fcm_device_id'),
        ),
        migrations.AddIndex(
            model_name='attestedfcmdevice',
            index=models.Index(fields=['uid', 'registration_id'], name='idx_fcm_device_uid_regid'),
        ),
    ]
