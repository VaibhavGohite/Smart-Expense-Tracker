import customtkinter as ctk

from ui.add_transaction import AddTransactionPage
from ui.transactions_page import TransactionsPage
from ui.dashboard_page import DashboardPage
from ui.analytics_page import AnalyticsPage


class AppController(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Smart Expense Tracker")
        self.geometry("1200x700")

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.current_page = None

        self.create_layout()

    def create_layout(self):

        # Sidebar
        # Sidebar
       self.sidebar = ctk.CTkFrame(
        self,
        width=250,
        corner_radius=0
)

       self.sidebar.pack(
         side="left",
        fill="y"
)

# Logo / Title
       title = ctk.CTkLabel(
         self.sidebar,
         text="💰 Smart Expense Tracker",
         font=("Arial", 20, "bold")
)

       title.pack(
         pady=(25, 10),
         padx=10
)

       separator = ctk.CTkLabel(
         self.sidebar,
         text="━━━━━━━━━━━━━━━━"
)

       separator.pack(pady=(0, 20))

# Dashboard Button
       dashboard_btn = ctk.CTkButton(
         self.sidebar,
         text="📊 Dashboard",
         height=45,
         command=self.show_dashboard
)

       dashboard_btn.pack(
         fill="x",
         padx=15,
         pady=8
)

# Add Transaction Button
       add_btn = ctk.CTkButton(
         self.sidebar,
         text="➕ Add Transaction",
         height=45,
         command=self.show_add_transaction
)

       add_btn.pack(
         fill="x",
         padx=15,
         pady=8
)

# Transactions Button
       transaction_btn = ctk.CTkButton(
          self.sidebar,
         text="📋 Transactions",
         height=45,
         command=self.show_transactions
)     

       transaction_btn.pack(
         fill="x",
         padx=15,
         pady=8
)

# Analytics Button
       analytics_btn = ctk.CTkButton(
         self.sidebar,
         text="📈 Analytics",
         height=45,
         command=self.show_analytics
)

       analytics_btn.pack(
         fill="x",
         padx=15,
         pady=8
)
       
      
    

        # Content Area
       self.content = ctk.CTkFrame(self)

       self.content.pack(
            side="right",
            fill="both",
            expand=True
        )

       self.show_dashboard()

    def clear_content(self):

        for widget in self.content.winfo_children():
            widget.destroy()

    def show_dashboard(self):

     self.clear_content()

     DashboardPage(self.content)

    def show_add_transaction(self):

        self.clear_content()

        AddTransactionPage(self.content)

    def show_transactions(self):

        self.clear_content()

        TransactionsPage(self.content)
        
    def show_analytics(self):

        self.clear_content()

        AnalyticsPage(self.content)