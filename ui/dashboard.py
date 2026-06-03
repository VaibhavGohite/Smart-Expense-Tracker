import customtkinter as ctk

from utils.constants import (
    APP_TITLE,
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    BACKGROUND_COLOR,
    CARD_COLOR,
    TEXT_COLOR,
    PRIMARY_COLOR
)


class Dashboard(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title(APP_TITLE)
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.configure(fg_color=BACKGROUND_COLOR)

        self.create_layout()

    def create_layout(self):

        # Sidebar
        self.sidebar = ctk.CTkFrame(
            self,
            width=220,
            corner_radius=0
        )
        self.sidebar.pack(
            side="left",
            fill="y"
        )

        title_label = ctk.CTkLabel(
            self.sidebar,
            text="💰 Smart Expense Tracker",
            font=("Arial", 20, "bold")
        )
        title_label.pack(pady=30)

        buttons = [
            "Dashboard",
            "Add Transaction",
            "Transactions",
            "Categories",
            "Analytics"
        ]

        for button_text in buttons:
            btn = ctk.CTkButton(
                self.sidebar,
                text=button_text
            )
            btn.pack(
                fill="x",
                padx=15,
                pady=5
            )

        # Main Content Area
        self.content = ctk.CTkFrame(
            self,
            fg_color=BACKGROUND_COLOR
        )
        self.content.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.create_dashboard_cards()

    def create_dashboard_cards(self):

        cards_frame = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )
        cards_frame.pack(
            fill="x",
            padx=20,
            pady=20
        )

        cards = [
            ("Total Income", "₹0"),
            ("Total Expense", "₹0"),
            ("Balance", "₹0"),
            ("Monthly Spend", "₹0")
        ]

        for title, value in cards:

            card = ctk.CTkFrame(
                cards_frame,
                width=180,
                height=120,
                fg_color=CARD_COLOR
            )

            card.pack(
                side="left",
                padx=10,
                pady=10
            )

            card.pack_propagate(False)

            ctk.CTkLabel(
                card,
                text=title,
                font=("Arial", 16)
            ).pack(pady=(20, 5))

            ctk.CTkLabel(
                card,
                text=value,
                font=("Arial", 22, "bold"),
                text_color=PRIMARY_COLOR
            ).pack()