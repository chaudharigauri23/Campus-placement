from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('campus', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='stu_details',
            name='Username',
            field=models.CharField(default='y1', help_text='Enter username ex:y16it***', max_length=9),
        ),
    ]
