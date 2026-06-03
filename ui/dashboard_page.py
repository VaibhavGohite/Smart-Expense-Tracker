import customtkinter as ctk

from ui.base_page import BasePage
from services.transaction_service import TransactionService


class DashboardPage(BasePage):

    def __init__(self, parent):
        super().__init__(parent)

        self.create_widgets()

    def create_widgets(self):

        income = TransactionService.get_total_income()
        expense = TransactionService.get_total_expense()
        balance = income - expense

        # Page Title
        title = ctk.CTkLabel(
            self,
            text="📊 Dashboard",
            font=("Arial", 32, "bold")
        )
        title.pack(pady=(20, 10))

        subtitle = ctk.CTkLabel(
            self,
            text="Financial Overview",
            font=("Arial", 16)
        )
        subtitle.pack(pady=(0, 20))

        # KPI Cards Container
        cards_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        cards_frame.pack(pady=20)

        self.create_card(
            cards_frame,
            "💰 Total Income",
            f"₹{income:,.2f}"
        )

        self.create_card(
            cards_frame,
            "💸 Total Expense",
            f"₹{expense:,.2f}"
        )

        self.create_card(
            cards_frame,
            "🏦 Current Balance",
            f"₹{balance:,.2f}"
        )

        # Recent Transactions Section
        recent_frame = ctk.CTkFrame(
            self,
            width=900,
            height=250
        )
        recent_frame.pack(
            padx=20,
            pady=20,
            fill="x"
        )

        recent_title = ctk.CTkLabel(
            recent_frame,
            text="Recent Transactions",
            font=("Arial", 22, "bold")
        )
        recent_title.pack(pady=(15, 10))

        transactions = (
            TransactionService
            .get_recent_transactions()
        )

        if not transactions:

            ctk.CTkLabel(
                recent_frame,
                text="No transactions available"
            ).pack(pady=10)

            return

        for transaction in transactions:

            text = (
                f"{transaction[1]}   |   "
                f"₹{transaction[2]}   |   "
                f"{transaction[3]}   |   "
                f"{transaction[4]}"
            )

            ctk.CTkLabel(
                recent_frame,
                text=text,
                font=("Arial", 14)
            ).pack(
                anchor="w",
                padx=20,
                pady=4
            )

    def create_card(
        self,
        parent,
        title,
        value
    ):

        card = ctk.CTkFrame(
            parent,
            width=260,
            height=140,
            corner_radius=15
        )

        card.pack(
            side="left",
            padx=15
        )

        card.pack_propagate(False)

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 16, "bold")
        ).pack(
            pady=(25, 10)
        )

        ctk.CTkLabel(
            card,
            text=value,
            font=("Arial", 26, "bold")
        ).pack()