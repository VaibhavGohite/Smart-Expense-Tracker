import customtkinter as ctk
from tkinter import messagebox

from tkcalendar import DateEntry

from models.transaction_model import Transaction
from services.transaction_service import TransactionService
from utils.validators import validate_amount, validate_text
from utils.helpers import get_current_date


class AddTransactionPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        self.pack(fill="both", expand=True)

        self.create_widgets()

    def create_widgets(self):

        title = ctk.CTkLabel(
            self,
            text="Add Transaction",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=20)

        # Type
        self.type_var = ctk.StringVar(value="Expense")

        self.type_menu = ctk.CTkOptionMenu(
            self,
            values=["Income", "Expense"],
            variable=self.type_var
        )
        self.type_menu.pack(pady=10)

        # Amount
        self.amount_entry = ctk.CTkEntry(
            self,
            placeholder_text="Amount"
        )
        self.amount_entry.pack(pady=10)

        # Category
        self.category_menu = ctk.CTkOptionMenu(
            self,
            values=[
                "Food",
                "Travel",
                "Shopping",
                "Bills",
                "Health",
                "Salary",
                "Freelance",
                "Investment",
                "Other"
            ]
        )
        self.category_menu.pack(pady=10)

        # Description
        self.description_entry = ctk.CTkEntry(
            self,
            placeholder_text="Description"
        )
        self.description_entry.pack(pady=10)

        # Date
        self.date_picker = DateEntry(
            self,
            width=20
        )
        self.date_picker.pack(pady=10)

        # Save Button
        save_btn = ctk.CTkButton(
            self,
            text="Save Transaction",
            command=self.save_transaction
        )
        save_btn.pack(pady=20)

    def save_transaction(self):

        amount = self.amount_entry.get().strip()
        description = self.description_entry.get().strip()

        if not validate_amount(amount):
            messagebox.showerror(
                "Validation Error",
                "Enter a valid amount."
            )
            return

        if not validate_text(description):
            messagebox.showerror(
                "Validation Error",
                "Description cannot be empty."
            )
            return

        transaction = Transaction(
            transaction_type=self.type_var.get(),
            amount=float(amount),
            category=self.category_menu.get(),
            description=description,
            transaction_date=self.date_picker.get_date().strftime("%Y-%m-%d")
        )

        TransactionService.add_transaction(transaction)

        messagebox.showinfo(
            "Success",
            "Transaction saved successfully."
        )

        self.amount_entry.delete(0, "end")
        self.description_entry.delete(0, "end")