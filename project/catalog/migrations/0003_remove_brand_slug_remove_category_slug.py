
from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('catalog', '0002_v2_catalog_expansion'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='brand',
            name='slug',
        ),
        migrations.RemoveField(
            model_name='category',
            name='slug',
        ),
    ]
