# import customtkinter as ctk


# class BasePage(ctk.CTkFrame):

#     def __init__(self, parent):
#         super().__init__(parent)

#         self.pack(
#             fill="both",
#             expand=True
#         )
import customtkinter as ctk


class BasePage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        self.parent = parent

        self.pack(
            fill="both",
            expand=True
        )