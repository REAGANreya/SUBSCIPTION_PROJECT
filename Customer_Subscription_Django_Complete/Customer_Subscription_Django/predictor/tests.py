from django.test import TestCase
from .models import PredictionRecord

class PredictionRecordTests(TestCase):
    def test_outcome_labels(self):
        record = PredictionRecord(
            age=28, monthly_income=1200000, internet_usage=45,
            previous_contacts=3, contact_duration=8, engagement_score=7,
            prediction=1, probability_subscribed=.8, probability_not_subscribed=.2,
        )
        self.assertEqual(record.outcome, "Subscribed")
