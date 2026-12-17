
from django import forms

QUESTIONS = [
    "I feel overwhelmed by my schoolwork.",
    "I find it hard to sleep at night because of worries.",
    "I get irritated easily.",
    "I feel lonely even around friends.",
    "I have trouble concentrating.",
    "I feel tired even after resting.",
    "I worry about my future.",
    "I have lost interest in activities I used to enjoy.",
    "I feel nervous or anxious most days.",
    "I feel like I can't handle my problems.",
]

CHOICES = [
    (0, "Never"),
    (1, "Sometimes"),
    (2, "Often"),
    (3, "Almost always"),
]


class QuestionnaireForm(forms.Form):

    name = forms.CharField(
        max_length=100,
        label="Full Name",
        widget=forms.TextInput(attrs={
            "placeholder": "Enter your full name",
            "class": "form-control"
        })
    )

    age = forms.IntegerField(
        min_value=10,
        max_value=25,
        label="Age",
        widget=forms.NumberInput(attrs={
            "placeholder": "Enter your age",
            "class": "form-control"
        })
    )

    gender = forms.ChoiceField(
        label="Gender",
        choices=[
            ("M", "Male"),
            ("F", "Female"),
            ("O", "Other")
        ],
        widget=forms.Select(attrs={
            "class": "form-control"
        })
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for i, question in enumerate(QUESTIONS):
            self.fields[f"q{i}"] = forms.ChoiceField(
                label=question,
                choices=CHOICES,
                widget=forms.RadioSelect
            )
