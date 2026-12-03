from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="PredictionRecord",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("age", models.PositiveSmallIntegerField()),
                ("monthly_income", models.PositiveBigIntegerField()),
                ("internet_usage", models.FloatField()),
                ("previous_contacts", models.PositiveSmallIntegerField()),
                ("contact_duration", models.FloatField()),
                ("engagement_score", models.FloatField()),
                ("prediction", models.PositiveSmallIntegerField()),
                ("probability_subscribed", models.FloatField()),
                ("probability_not_subscribed", models.FloatField()),
            ],
            options={"ordering": ["-created_at"]},
        ),
    ]
