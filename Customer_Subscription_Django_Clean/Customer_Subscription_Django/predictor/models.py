from django.db import models

class PredictionRecord(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    age = models.PositiveSmallIntegerField()
    monthly_income = models.PositiveBigIntegerField()
    internet_usage = models.FloatField()
    previous_contacts = models.PositiveSmallIntegerField()
    contact_duration = models.FloatField()
    engagement_score = models.FloatField()
    prediction = models.PositiveSmallIntegerField()
    probability_subscribed = models.FloatField()
    probability_not_subscribed = models.FloatField()

    class Meta:
        ordering = ["-created_at"]

    @property
    def outcome(self):
        return "Subscribed" if self.prediction == 1 else "Not subscribed"

    def __str__(self):
        return f"{self.outcome} — {self.created_at:%Y-%m-%d %H:%M}"
