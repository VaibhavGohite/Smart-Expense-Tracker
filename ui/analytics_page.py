# import customtkinter as ctk
# from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
# from matplotlib.figure import Figure
# from tkinter import messagebox

# from ui.base_page import BasePage
# from services.transaction_service import TransactionService


# class AnalyticsPage(BasePage):

#     def __init__(self, parent):
#         super().__init__(parent)

#         self.create_widgets()

#     def create_widgets(self):

#         title = ctk.CTkLabel(
#             self,
#             text="Analytics Dashboard",
#             font=("Arial", 24, "bold")
#         )
#         title.pack(pady=20)

#         chart_frame = ctk.CTkFrame(self)
#         chart_frame.pack(fill="both", expand=True, padx=20, pady=20)

#         self.create_pie_chart(chart_frame)
#         self.create_bar_chart(chart_frame)
        
#         export_btn = ctk.CTkButton(
#           self,
#           text="Export CSV Report",
#           command=self.export_report
# )
   
#         export_btn.pack(pady=10) 

#     def create_pie_chart(self, parent):

#         data = TransactionService.get_expense_by_category()

#         if not data:
#             return

#         categories = [row[0] for row in data]
#         amounts = [row[1] for row in data]

#         figure = Figure(figsize=(4, 4), dpi=100)
#         ax = figure.add_subplot(111)

#         ax.pie(
#             amounts,
#             labels=categories,
#             autopct="%1.1f%%"
#         )

#         ax.set_title("Expense by Category")

#         canvas = FigureCanvasTkAgg(
#             figure,
#             master=parent
#         )

#         canvas.draw()
#         canvas.get_tk_widget().pack(
#             side="left",
#             padx=20,
#             pady=20
#         )

#     def create_bar_chart(self, parent):

#         data = TransactionService.get_income_vs_expense()

#         if not data:
#             return

#         labels = [row[0] for row in data]
#         values = [row[1] for row in data]

#         figure = Figure(figsize=(4, 4), dpi=100)
#         ax = figure.add_subplot(111)

#         ax.bar(labels, values)

#         ax.set_title("Income vs Expense")

#         canvas = FigureCanvasTkAgg(
#             figure,
#             master=parent
#         )

#         canvas.draw()
#         canvas.get_tk_widget().pack(
#             side="right",
#             padx=20,
#             pady=20
#         )
#     def export_report(self):

#         path = (TransactionService.export_to_csv()
#     )

#         messagebox.showinfo(
#         "Export Successful",
#         f"Report saved:\n{path}"
#     )

import customtkinter as ctk
from tkinter import messagebox

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from ui.base_page import BasePage
from services.transaction_service import TransactionService


class AnalyticsPage(BasePage):

    def __init__(self, parent):
        super().__init__(parent)

        self.create_widgets()

    def create_widgets(self):

        title = ctk.CTkLabel(
            self,
            text="Analytics Dashboard",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=20)

        # Export Button
        export_btn = ctk.CTkButton(
            self,
            text="Export CSV Report",
            command=self.export_report
        )
        export_btn.pack(pady=10)

        # Charts Container
        chart_frame = ctk.CTkFrame(self)
        chart_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        self.create_pie_chart(chart_frame)
        self.create_bar_chart(chart_frame)

    def create_pie_chart(self, parent):

        data = TransactionService.get_expense_by_category()

        if not data:
            return

        categories = [row[0] for row in data]
        amounts = [row[1] for row in data]

        figure = Figure(figsize=(4, 4), dpi=100)
        ax = figure.add_subplot(111)

        ax.pie(
            amounts,
            labels=categories,
            autopct="%1.1f%%"
        )

        ax.set_title("Expense by Category")

        canvas = FigureCanvasTkAgg(
            figure,
            master=parent
        )

        canvas.draw()

        canvas.get_tk_widget().pack(
            side="left",
            padx=20,
            pady=20
        )

    def create_bar_chart(self, parent):

        data = TransactionService.get_income_vs_expense()

        if not data:
            return

        labels = [row[0] for row in data]
        values = [row[1] for row in data]

        figure = Figure(figsize=(4, 4), dpi=100)
        ax = figure.add_subplot(111)

        ax.bar(labels, values)

        ax.set_title("Income vs Expense")

        canvas = FigureCanvasTkAgg(
            figure,
            master=parent
        )

        canvas.draw()

        canvas.get_tk_widget().pack(
            side="right",
            padx=20,
            pady=20
        )

    def export_report(self):

        path = TransactionService.export_to_csv()

        messagebox.showinfo(
            "Export Successful",
            f"Report saved:\n{path}"
        )