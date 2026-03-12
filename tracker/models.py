"""Database models for the SpendWise tracker."""
from django.db import models


class Transaction(models.Model):
    """Stores an income or expense entry."""

    INCOME = "Income"
    EXPENSE = "Expense"

    TRANSACTION_TYPE_CHOICES = [
        (INCOME, "Income"),
        (EXPENSE, "Expense"),
    ]

    CATEGORY_CHOICES = [
        ("Food", "Food"),
        ("Rent", "Rent"),
        ("Salary", "Salary"),
        ("Shopping", "Shopping"),
        ("Other", "Other"),
    ]

    description = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    transaction_type = models.CharField(
        max_length=10,
        choices=TRANSACTION_TYPE_CHOICES,
    )
    date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date", "-created_at"]

    def __str__(self):
        return f"{self.description} ({self.transaction_type})"
