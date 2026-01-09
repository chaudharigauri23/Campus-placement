
import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='stu_details',
            fields=[
                ('Id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('Phone_number', models.CharField(help_text='*required', max_length=10, validators=[django.core.validators.MaxLengthValidator(10), django.core.validators.MinLengthValidator(10)])),
                ('Fathers_name', models.CharField(help_text='*required', max_length=30)),
                ('Mothers_name', models.CharField(help_text='*required', max_length=30)),
                ('Gender', models.CharField(choices=[('male', 'male'), ('female', 'female'), ('others', 'others')], max_length=10)),
                ('Place', models.CharField(max_length=30)),
                ('Branch', models.CharField(choices=[('IT', 'information technology'), ('me', 'mech'), ('ce', 'civil'), ('eee', 'eee'), ('ece', 'ece'), ('ch', 'chemical'), ('cse', 'cse')], max_length=10)),
                ('Cgpa_Btech', models.FloatField(help_text='*required', validators=[django.core.validators.MinValueValidator(0), django.core.validators.MaxValueValidator(10)])),
                ('Class_10_cgpa', models.FloatField(help_text='*required', validators=[django.core.validators.MinValueValidator(0), django.core.validators.MaxValueValidator(10)])),
                ('Class_12_percentage', models.FloatField(help_text='*required', validators=[django.core.validators.MinValueValidator(0), django.core.validators.MaxValueValidator(10)])),
                ('Certifications_count', models.IntegerField()),
                ('Internship', models.CharField(choices=[('yes', 'yes'), ('no', 'no')], max_length=10)),
                ('Languages', models.CharField(help_text='*required', max_length=100)),
                ('Sop', models.CharField(help_text='*required', max_length=500)),
                ('DOB', models.DateField(help_text='*format is YYYY-MM-DD')),
            ],
        ),
    ]
