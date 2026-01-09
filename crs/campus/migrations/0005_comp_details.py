import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('campus', '0004_stu_details_name'),
    ]

    operations = [
        migrations.CreateModel(
            name='comp_details',
            fields=[
                ('Id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('Username', models.CharField(help_text='*required', max_length=30)),
                ('Company_name', models.CharField(help_text='*required', max_length=30)),
                ('Est_year', models.CharField(help_text='*required', max_length=4)),
                ('Hr_name', models.CharField(help_text='*required', max_length=30)),
                ('Hr_phn', models.CharField(help_text='*required', max_length=10, validators=[django.core.validators.MinValueValidator(10), django.core.validators.MaxValueValidator(10)])),
                ('Headquaters', models.CharField(help_text='*required', max_length=30)),
                ('About', models.CharField(help_text='*required', max_length=1000)),
                ('Type', models.CharField(max_length=10)),
                ('Email', models.EmailField(help_text='Required. Inform a valid email address.', max_length=254)),
            ],
        ),
    ]
