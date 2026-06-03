# from services.transaction_service import TransactionService

# print(TransactionService.get_all_transactions())

from ui.app_controller import AppController

app = AppController()
app.mainloop()
# import customtkinter as ctk

# from ui.add_transaction import AddTransactionPage

# ctk.set_appearance_mode("dark")

# app = ctk.CTk()
# app.geometry("700x600")

# AddTransactionPage(app)

# app.mainloop() 
# from ui.dashboard import Dashboard

# app = Dashboard()
# app.mainloop()

# from database.db import database

# database.initialize_database()

# print("Database initialized successfully!")


# from database.db import database
# from models.transaction_model import Transaction
# from services.transaction_service import TransactionService

# database.initialize_database()

# transaction = Transaction(
#     transaction_type="Expense",
#     amount=500,
#     category="Food",
#     description="Lunch",
#     transaction_date="2026-06-02"
# )

# TransactionService.add_transaction(transaction)

# transactions = TransactionService.get_all_transactions()

# print(transactions)