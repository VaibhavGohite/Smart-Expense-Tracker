# import tkinter as tk
# from tkinter import ttk
# import customtkinter as ctk
# from tkinter import messagebox

# from ui.base_page import BasePage
# from services.transaction_service import TransactionService


# class TransactionsPage(BasePage):

#     def __init__(self, parent):
#         super().__init__(parent)

#         self.create_widgets()
#         self.load_transactions()

#     def create_widgets(self):

#         title = tk.Label(
#             self,
#             text="Transactions",
#             font=("Arial", 20, "bold")
#         )
#         title.pack(pady=10)

#         # Search Frame
#         search_frame = tk.Frame(self)
#         search_frame.pack(fill="x", padx=10)

#         self.search_entry = tk.Entry(search_frame)
#         self.search_entry.pack(
#             side="left",
#             fill="x",
#             expand=True,
#             padx=5
#         )

#         search_btn = tk.Button(
#             search_frame,
#             text="Search",
#             command=self.search_transactions
#         )
#         search_btn.pack(side="left", padx=5)

#         refresh_btn = tk.Button(
#             search_frame,
#             text="Refresh",
#             command=self.load_transactions
#         )
#         refresh_btn.pack(side="left", padx=5)
        
        
#         edit_btn = tk.Button(
#            search_frame,
#            text="Edit Selected",
#            command=self.edit_transaction
# )

#         edit_btn.pack(side="right", padx=5)

#         delete_btn = tk.Button(
#             search_frame,
#             text="Delete Selected",
#             command=self.delete_transaction
#         )
#         delete_btn.pack(side="right", padx=5)

#         # Table
#         columns = (
#             "ID",
#             "Type",
#             "Amount",
#             "Category",
#             "Description",
#             "Date"
#         )

#         self.tree = ttk.Treeview(
#             self,
#             columns=columns,
#             show="headings"
#         )

#         for col in columns:
#             self.tree.heading(col, text=col)
#             self.tree.column(col, anchor="center")

#         self.tree.pack(
#             fill="both",
#             expand=True,
#             padx=10,
#             pady=10
#         )

#     def load_transactions(self):

#         for row in self.tree.get_children():
#             self.tree.delete(row)

#         transactions = (
#             TransactionService.get_all_transactions()
#         )

#         for transaction in transactions:

#             self.tree.insert(
#                 "",
#                 "end",
#                 values=(
#                     transaction[0],
#                     transaction[1],
#                     transaction[2],
#                     transaction[3],
#                     transaction[4],
#                     transaction[5]
#                 )
#             )

#     def search_transactions(self):

#         keyword = self.search_entry.get().strip()

#         for row in self.tree.get_children():
#             self.tree.delete(row)

#         data = (
#             TransactionService
#             .search_transactions(keyword)
#         )

#         for transaction in data:

#             self.tree.insert(
#                 "",
#                 "end",
#                 values=(
#                     transaction[0],
#                     transaction[1],
#                     transaction[2],
#                     transaction[3],
#                     transaction[4],
#                     transaction[5]
#                 )
#             )

#     def delete_transaction(self):

#         selected = self.tree.selection()

#         if not selected:
#             messagebox.showwarning(
#                 "Warning",
#                 "Select a transaction first."
#             )
#             return

#         item = self.tree.item(selected[0])

#         transaction_id = item["values"][0]

#         TransactionService.delete_transaction(
#             transaction_id
#         )

#         messagebox.showinfo(
#             "Success",
#             "Transaction deleted."
#         )

#         self.load_transactions()
        
#         def edit_transaction(self):

#          selected = self.tree.selection()

#          if not selected:
#           messagebox.showwarning(
#             "Warning",
#             "Select a transaction first."
#         )
#           return

#          item = self.tree.item(selected[0])

#          values = item["values"]

#          EditTransactionWindow(
#           self,
#           values,
#           self.load_transactions
#     )

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import customtkinter as ctk

from ui.base_page import BasePage
from services.transaction_service import TransactionService


class TransactionsPage(BasePage):

    def __init__(self, parent):
        super().__init__(parent)

        self.create_widgets()
        self.load_transactions()

    def create_widgets(self):

        title = tk.Label(
            self,
            text="Transactions",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=10)

        # Search Frame
        search_frame = tk.Frame(self)
        search_frame.pack(fill="x", padx=10)

        self.search_entry = tk.Entry(search_frame)
        self.search_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=5
        )

        search_btn = tk.Button(
            search_frame,
            text="Search",
            command=self.search_transactions
        )
        search_btn.pack(side="left", padx=5)

        refresh_btn = tk.Button(
            search_frame,
            text="Refresh",
            command=self.load_transactions
        )
        refresh_btn.pack(side="left", padx=5)

        edit_btn = tk.Button(
            search_frame,
            text="Edit Selected",
            command=self.edit_transaction
        )
        edit_btn.pack(side="right", padx=5)

        delete_btn = tk.Button(
            search_frame,
            text="Delete Selected",
            command=self.delete_transaction
        )
        delete_btn.pack(side="right", padx=5)
        
        
        style = ttk.Style()

        style.configure(
         "Treeview",
          rowheight=30,
          font=("Arial", 10)
)

        style.configure(
         "Treeview.Heading",
         font=("Arial", 10, "bold")
)

        # Table
        columns = (
            "ID",
            "Type",
            "Amount",
            "Category",
            "Description",
            "Date"
        )

        # Table Frame
        table_frame = tk.Frame(self)
        table_frame.pack(
          fill="both",
         expand=True,
         padx=10,
         pady=10
)

        self.tree = ttk.Treeview(
          table_frame,
          columns=columns,
         show="headings"
)

# Column Widths
        self.tree.column("ID", width=60, anchor="center")
        self.tree.column("Type", width=120, anchor="center")
        self.tree.column("Amount", width=120, anchor="center")
        self.tree.column("Category", width=150, anchor="center")
        self.tree.column("Description", width=250, anchor="w")
        self.tree.column("Date", width=120, anchor="center")

        for col in columns:
         self.tree.heading(col, text=col)

# Scrollbar
        scrollbar = ttk.Scrollbar(
          table_frame,
         orient="vertical",
         command=self.tree.yview
)

        self.tree.configure(
         yscrollcommand=scrollbar.set
)

        scrollbar.pack(
         side="right",
          fill="y"
)

        self.tree.pack(
          side="left",
         fill="both",
         expand=True
)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center")

        self.tree.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

    def load_transactions(self):

        for row in self.tree.get_children():
            self.tree.delete(row)

        transactions = TransactionService.get_all_transactions()

        for transaction in transactions:
            self.tree.insert(
                "",
                "end",
                values=(
                    transaction[0],
                    transaction[1],
                    transaction[2],
                    transaction[3],
                    transaction[4],
                    transaction[5]
                )
            )

    def search_transactions(self):

        keyword = self.search_entry.get().strip()

        for row in self.tree.get_children():
            self.tree.delete(row)

        data = TransactionService.search_transactions(keyword)

        for transaction in data:
            self.tree.insert(
                "",
                "end",
                values=(
                    transaction[0],
                    transaction[1],
                    transaction[2],
                    transaction[3],
                    transaction[4],
                    transaction[5]
                )
            )

    def delete_transaction(self):

        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Select a transaction first."
            )
            return

        item = self.tree.item(selected[0])

        transaction_id = item["values"][0]

        TransactionService.delete_transaction(
            transaction_id
        )

        messagebox.showinfo(
            "Success",
            "Transaction deleted."
        )

        self.load_transactions()

    def edit_transaction(self):

        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Select a transaction first."
            )
            return

        item = self.tree.item(selected[0])

        values = item["values"]

        EditTransactionWindow(
            self,
            values,
            self.load_transactions
        )


class EditTransactionWindow(ctk.CTkToplevel):

    def __init__(
        self,
        parent,
        transaction_data,
        refresh_callback
    ):
        super().__init__(parent)

        self.transaction_data = transaction_data
        self.refresh_callback = refresh_callback

        self.title("Edit Transaction")
        self.geometry("400x450")

        self.create_widgets()

    def create_widgets(self):

        self.transaction_id = self.transaction_data[0]

        ctk.CTkLabel(
            self,
            text="Edit Transaction",
            font=("Arial", 20, "bold")
        ).pack(pady=15)

        self.type_var = ctk.StringVar(
            value=self.transaction_data[1]
        )

        self.type_menu = ctk.CTkOptionMenu(
            self,
            values=["Income", "Expense"],
            variable=self.type_var
        )
        self.type_menu.pack(pady=10)

        self.amount_entry = ctk.CTkEntry(self)
        self.amount_entry.pack(pady=10)
        self.amount_entry.insert(
            0,
            str(self.transaction_data[2])
        )

        self.category_entry = ctk.CTkEntry(self)
        self.category_entry.pack(pady=10)
        self.category_entry.insert(
            0,
            str(self.transaction_data[3])
        )

        self.description_entry = ctk.CTkEntry(self)
        self.description_entry.pack(pady=10)
        self.description_entry.insert(
            0,
            str(self.transaction_data[4])
        )

        self.date_entry = ctk.CTkEntry(self)
        self.date_entry.pack(pady=10)
        self.date_entry.insert(
            0,
            str(self.transaction_data[5])
        )

        save_btn = ctk.CTkButton(
            self,
            text="Update Transaction",
            command=self.update_transaction
        )
        save_btn.pack(pady=20)

    def update_transaction(self):

        TransactionService.update_transaction(
            self.transaction_id,
            self.type_var.get(),
            float(self.amount_entry.get()),
            self.category_entry.get(),
            self.description_entry.get(),
            self.date_entry.get()
        )

        messagebox.showinfo(
            "Success",
            "Transaction updated successfully."
        )

        self.refresh_callback()

        self.destroy()