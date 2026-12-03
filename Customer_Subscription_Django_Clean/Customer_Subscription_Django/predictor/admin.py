from django.contrib import admin
from .models import PredictionRecord

@admin.register(PredictionRecord)
class PredictionRecordAdmin(admin.ModelAdmin):
    list_display = ("created_at", "age", "monthly_income", "prediction", "probability_subscribed")
    list_filter = ("prediction", "created_at")
    search_fields = ("age",)
