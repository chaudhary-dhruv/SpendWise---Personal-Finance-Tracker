"""Function-based views for the SpendWise tracker."""
from django.contrib import messages
from django.db.models import DecimalField, Sum, Value
from django.db.models.functions import Coalesce
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TransactionForm
from .models import Transaction


def dashboard(request):
    """Show the financial summary and transaction history."""
    transactions = Transaction.objects.all()
    zero_amount = Value(0, output_field=DecimalField(max_digits=10, decimal_places=2))

    total_income = Transaction.objects.filter(
        transaction_type=Transaction.INCOME
    ).aggregate(total=Coalesce(Sum("amount"), zero_amount))["total"]
    total_expenses = Transaction.objects.filter(
        transaction_type=Transaction.EXPENSE
    ).aggregate(total=Coalesce(Sum("amount"), zero_amount))["total"]
    balance = total_income - total_expenses

    context = {
        "transactions": transactions,
        "total_income": total_income,
        "total_expenses": total_expenses,
        "balance": balance,
    }
    return render(request, "tracker/dashboard.html", context)


def add_transaction(request):
    """Create a new transaction."""
    if request.method == "POST":
        form = TransactionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Transaction added successfully.")
            return redirect("dashboard")
    else:
        form = TransactionForm()

    return render(
        request,
        "tracker/transaction_form.html",
        {"form": form, "page_title": "Add Transaction", "button_text": "Save"},
    )


def edit_transaction(request, transaction_id):
    """Update an existing transaction."""
    transaction = get_object_or_404(Transaction, id=transaction_id)

    if request.method == "POST":
        form = TransactionForm(request.POST, instance=transaction)
        if form.is_valid():
            form.save()
            messages.success(request, "Transaction updated successfully.")
            return redirect("dashboard")
    else:
        form = TransactionForm(instance=transaction)

    return render(
        request,
        "tracker/transaction_form.html",
        {"form": form, "page_title": "Edit Transaction", "button_text": "Update"},
    )


def delete_transaction(request, transaction_id):
    """Delete a transaction after confirmation."""
    transaction = get_object_or_404(Transaction, id=transaction_id)

    if request.method == "POST":
        transaction.delete()
        messages.success(request, "Transaction deleted successfully.")
        return redirect("dashboard")

    return render(
        request,
        "tracker/transaction_confirm_delete.html",
        {"transaction": transaction},
    )
