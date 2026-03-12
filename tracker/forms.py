"""Forms for creating and updating transactions."""
from django import forms
from django.core.exceptions import ValidationError

from .models import Transaction


class TransactionForm(forms.ModelForm):
    """Model form with beginner-friendly validation."""

    date = forms.DateField(
        widget=forms.DateInput(attrs={"type": "date"}),
    )

    class Meta:
        model = Transaction
        fields = ["description", "amount", "category", "transaction_type", "date"]
        widgets = {
            "description": forms.TextInput(
                attrs={"placeholder": "e.g. Grocery shopping"}
            ),
            "amount": forms.NumberInput(
                attrs={"placeholder": "0.00", "step": "0.01", "min": "0.01"}
            ),
        }

    def clean_description(self):
        description = self.cleaned_data["description"].strip()
        if not description:
            raise ValidationError("Description cannot be empty.")
        return description

    def clean_amount(self):
        amount = self.cleaned_data["amount"]
        if amount <= 0:
            raise ValidationError("Amount must be greater than 0.")
        return amount
