"""Basic tests for the SpendWise tracker."""
from datetime import date
from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .models import Transaction


class TransactionModelTests(TestCase):
    def test_string_representation(self):
        transaction = Transaction.objects.create(
            description="Monthly salary",
            amount=Decimal("2500.00"),
            category="Salary",
            transaction_type=Transaction.INCOME,
            date=date.today(),
        )

        self.assertIn("Monthly salary", str(transaction))


class DashboardViewTests(TestCase):
    def test_dashboard_loads_successfully(self):
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "tracker/dashboard.html")

    def test_add_transaction_creates_record(self):
        response = self.client.post(
            reverse("add_transaction"),
            {
                "description": "Groceries",
                "amount": "120.50",
                "category": "Food",
                "transaction_type": Transaction.EXPENSE,
                "date": "2026-03-12",
            },
        )

        self.assertRedirects(response, reverse("dashboard"))
        self.assertEqual(Transaction.objects.count(), 1)
