from django.contrib import messages
from django.db.models import Avg, Count
from django.shortcuts import render, redirect
from .models import PredictionRecord
from .services import predict_subscription

FIELDS = [
    ("age", "Age", "number", "18", "100", "28"),
    ("monthly_income", "Monthly income (UGX)", "number", "0", "", "1200000"),
    ("internet_usage", "Internet usage (GB/month)", "number", "0", "", "45"),
    ("previous_contacts", "Previous contacts", "number", "0", "", "3"),
    ("contact_duration", "Contact duration (minutes)", "number", "0", "", "8"),
    ("engagement_score", "Engagement score (1–10)", "number", "1", "10", "7"),
]

def dashboard(request):
    total = PredictionRecord.objects.count()
    subscribed = PredictionRecord.objects.filter(prediction=1).count()
    not_subscribed = total - subscribed
    rate = (subscribed / total * 100) if total else 0
    recent = PredictionRecord.objects.all()[:5]
    return render(request, "predictor/dashboard.html", {
        "total": total, "subscribed": subscribed, "not_subscribed": not_subscribed,
        "rate": rate, "recent": recent,
    })

def predict(request):
    if request.method == "POST":
        try:
            values = {key: request.POST.get(key, "").strip() for key, *_ in FIELDS}
            if any(value == "" for value in values.values()):
                raise ValueError("Please complete all customer fields.")
            values = {
                "age": int(values["age"]),
                "monthly_income": int(values["monthly_income"]),
                "internet_usage": float(values["internet_usage"]),
                "previous_contacts": int(values["previous_contacts"]),
                "contact_duration": float(values["contact_duration"]),
                "engagement_score": float(values["engagement_score"]),
            }
            if not 1 <= values["age"] <= 100:
                raise ValueError("Age must be between 1 and 100.")
            if values["monthly_income"] < 0 or values["internet_usage"] < 0 or values["previous_contacts"] < 0 or values["contact_duration"] < 0:
                raise ValueError("Income, usage, contacts and duration cannot be negative.")
            if not 1 <= values["engagement_score"] <= 10:
                raise ValueError("Engagement score must be between 1 and 10.")
            result = predict_subscription(values)
            record = PredictionRecord.objects.create(**values, **result)
            return render(request, "predictor/result.html", {"record": record})
        except (ValueError, TypeError, FileNotFoundError) as exc:
            messages.error(request, str(exc))
    return render(request, "predictor/predict.html", {"fields": FIELDS})

def history(request):
    records = PredictionRecord.objects.all()[:100]
    return render(request, "predictor/history.html", {"records": records})

def analytics(request):
    total = PredictionRecord.objects.count()
    summary = PredictionRecord.objects.values("prediction").annotate(count=Count("id"))
    subscribed = next((x["count"] for x in summary if x["prediction"] == 1), 0)
    not_subscribed = total - subscribed
    average_probability = PredictionRecord.objects.aggregate(v=Avg("probability_subscribed"))["v"] or 0
    return render(request, "predictor/analytics.html", {
        "total": total, "subscribed": subscribed, "not_subscribed": not_subscribed,
        "average_probability": average_probability,
    })

def about(request):
    return render(request, "predictor/about.html")
