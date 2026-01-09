from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('campus', '0005_comp_details'),
    ]

    operations = [
        migrations.CreateModel(
            name='job_pos',
            fields=[
                ('Id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('Job_id', models.CharField(help_text='*required', max_length=30, unique=True)),
                ('Username', models.CharField(help_text='*required', max_length=30)),
                ('Company_name', models.CharField(help_text='*required', max_length=30)),
                ('Designation', models.CharField(help_text='*required', max_length=30)),
                ('Salary', models.IntegerField(help_text='*required')),
                ('Bond_years', models.IntegerField(help_text='*required')),
                ('Information_technology', models.CharField(choices=[('yes', 'yes'), ('no', 'no')], max_length=10)),
                ('Mtech', models.CharField(choices=[('yes', 'yes'), ('no', 'no')], max_length=10)),
                ('Civil', models.CharField(choices=[('yes', 'yes'), ('no', 'no')], max_length=10)),
                ('EEE', models.CharField(choices=[('yes', 'yes'), ('no', 'no')], max_length=10)),
                ('ECE', models.CharField(choices=[('yes', 'yes'), ('no', 'no')], max_length=10)),
                ('Chemical', models.CharField(choices=[('yes', 'yes'), ('no', 'no')], max_length=10)),
                ('CSE', models.CharField(choices=[('yes', 'yes'), ('no', 'no')], max_length=10)),
            ],
        ),
        migrations.AlterField(
            model_name='comp_details',
            name='type',
            field=models.CharField(max_length=100),
        ),
        migrations.AlterField(
            model_name='stu_details',
            name='branch',
            field=models.CharField(choices=[('it', 'information_technology'), ('me', 'mech'), ('ce', 'civil'), ('eee', 'eee'), ('ece', 'ece'), ('ch', 'chemical'), ('cse', 'cse')], max_length=10),
        ),
    ]
