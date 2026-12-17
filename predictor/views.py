
from django.shortcuts import render, redirect
from .forms import QuestionnaireForm, QUESTIONS, CHOICES
from .models import StressRecord
from .scorer import compute_score


def index(request):
    return render(request, "predictor/index.html")


def questionnaire(request):
    if request.method == "POST":
        form = QuestionnaireForm(request.POST)

        if form.is_valid():
            d = form.cleaned_data

            answers = [
                int(d[f"q{i}"])
                for i in range(len(QUESTIONS))
            ]

            total, level, pct = compute_score(answers)

            rec = StressRecord.objects.create(
                name=d["name"],
                age=d["age"],
                gender=d["gender"],
                answers=answers,
                score=total,
                level=level
            )

            request.session["last_id"] = rec.id

            return redirect("result")

    else:
        form = QuestionnaireForm()

    return render(
        request,
        "predictor/questionnaire.html",
        {"form": form}
    )


def result(request):
    rid = request.session.get("last_id")

    rec = StressRecord.objects.filter(
        id=rid
    ).first() if rid else None

    return render(
        request,
        "predictor/result.html",
        {"rec": rec}
    )


def history(request):
    records = list(
        StressRecord.objects.all().order_by("-created_at")
    )

    choice_labels = dict(CHOICES)

    gender_labels = {
        "M": "Male",
        "F": "Female",
        "O": "Other"
    }

    for record in records:
        record.answer_details = [
            {
                "question": question,
                "answer": choice_labels.get(int(answer), "Unknown")
            }
            for question, answer in zip(QUESTIONS, record.answers)
        ]

        record.gender_display = gender_labels.get(
            record.gender, "Not specified"
        )

    return render(
        request,
        "predictor/history.html",
        {
            "records": records,
            "total_records": len(records)
        }
    )
