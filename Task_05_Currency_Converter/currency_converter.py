
import tkinter as tk
from tkinter import ttk, messagebox
import requests
import threading
import math
from datetime import datetime

BG = "#0F172A"
CARD = "#1E293B"
INPUT = "#334155"
WHITE = "#FFFFFF"
GRAY = "#94A3B8"
BLUE = "#38BDF8"
GREEN = "#4ADE80"

CURRENCIES = {
    "INR": "Indian Rupee",
    "USD": "US Dollar",
    "EUR": "Euro",
    "GBP": "British Pound",
    "AED": "UAE Dirham",
    "SAR": "Saudi Riyal",
    "JPY": "Japanese Yen",
    "CAD": "Canadian Dollar",
    "AUD": "Australian Dollar",
    "SGD": "Singapore Dollar",
    "CNY": "Chinese Yuan",
    "CHF": "Swiss Franc",
    "KWD": "Kuwaiti Dinar",
    "QAR": "Qatari Riyal",
    "NZD": "New Zealand Dollar",
    "MYR": "Malaysian Ringgit",
    "KRW": "South Korean Won",
    "ZAR": "South African Rand",
    "THB": "Thai Baht",
    "OMR": "Omani Rial"
}


class CurrencyMaster:

    def __init__(self, root):

        self.root = root
        self.root.title("CurrencyMaster - Currency Converter")
        self.root.geometry("1000x750")
        self.root.minsize(700, 550)
        self.root.state("zoomed")
        self.root.configure(bg=BG)

        self.from_currency = tk.StringVar(value="USD")
        self.to_currency = tk.StringVar(value="INR")

        self.create_ui()

    def create_ui(self):

        # Application heading
        tk.Label(
            self.root,
            text="CurrencyMaster",
            font=("Segoe UI", 30, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(pady=(10, 0))

        tk.Label(
            self.root,
            text="Convert. Calculate. Explore.",
            font=("Segoe UI", 12),
            bg=BG,
            fg=GRAY
        ).pack(pady=(0, 10))

        # Footer
        tk.Label(
            self.root,
            text="Python Development Internship | Noor Mohammad",
            font=("Segoe UI", 10),
            bg=BG,
            fg=GRAY
        ).pack(side="bottom", pady=8)

        # Main conversion card
        container = tk.Frame(
            self.root,
            bg=CARD,
            padx=25,
            pady=12
        )

        container.pack(
            fill="x",
            padx=35,
            pady=5
        )

        tk.Label(
            container,
            text="Enter Amount",
            font=("Segoe UI", 12, "bold"),
            bg=CARD,
            fg=WHITE
        ).pack(pady=3)

        self.amount_entry = tk.Entry(
            container,
            font=("Segoe UI", 24, "bold"),
            justify="center",
            bg=INPUT,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat"
        )

        self.amount_entry.pack(
            fill="x",
            ipady=7,
            pady=5
        )

        self.amount_entry.insert(0, "100")

        # Currency selection
        currency_frame = tk.Frame(
            container,
            bg=CARD
        )

        currency_frame.pack(
            fill="x",
            pady=10
        )

        currency_frame.columnconfigure(0, weight=1)
        currency_frame.columnconfigure(2, weight=1)

        tk.Label(
            currency_frame,
            text="From Currency",
            font=("Segoe UI", 12, "bold"),
            bg=CARD,
            fg=WHITE
        ).grid(row=0, column=0, pady=5)

        tk.Label(
            currency_frame,
            text="To Currency",
            font=("Segoe UI", 12, "bold"),
            bg=CARD,
            fg=WHITE
        ).grid(row=0, column=2, pady=5)

        self.from_box = ttk.Combobox(
            currency_frame,
            textvariable=self.from_currency,
            values=list(CURRENCIES.keys()),
            state="readonly",
            font=("Segoe UI", 14)
        )

        self.from_box.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=10,
            ipady=5
        )

        self.to_box = ttk.Combobox(
            currency_frame,
            textvariable=self.to_currency,
            values=list(CURRENCIES.keys()),
            state="readonly",
            font=("Segoe UI", 14)
        )

        self.to_box.grid(
            row=1,
            column=2,
            sticky="ew",
            padx=10,
            ipady=5
        )

        self.swap_button = tk.Button(
            currency_frame,
            text="Swap",
            command=self.swap_currencies,
            font=("Segoe UI", 11, "bold"),
            bg="#475569",
            fg=WHITE,
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=7
        )

        self.swap_button.grid(
            row=1,
            column=1,
            padx=5
        )

        # Action buttons
        button_frame = tk.Frame(
            container,
            bg=CARD
        )

        button_frame.pack(pady=5)

        self.convert_button = tk.Button(
            button_frame,
            text="Convert Currency",
            command=self.start_conversion,
            font=("Segoe UI", 13, "bold"),
            bg="#2563EB",
            fg=WHITE,
            relief="flat",
            cursor="hand2",
            padx=25,
            pady=9
        )

        self.convert_button.pack(
            side="left",
            padx=5
        )

        self.reset_button = tk.Button(
            button_frame,
            text="Reset",
            command=self.reset_fields,
            font=("Segoe UI", 13, "bold"),
            bg="#DC2626",
            fg=WHITE,
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=9
        )

        self.reset_button.pack(
            side="left",
            padx=5
        )

        # Conversion result
        tk.Label(
            container,
            text="Converted Amount",
            font=("Segoe UI", 12),
            bg=CARD,
            fg=GRAY
        ).pack(pady=(10, 0))

        self.result_label = tk.Label(
            container,
            text="0.00",
            font=("Segoe UI", 32, "bold"),
            bg=CARD,
            fg=GREEN
        )

        self.result_label.pack(pady=3)

        self.rate_label = tk.Label(
            container,
            text="Exchange rate will appear here",
            font=("Segoe UI", 12),
            bg=CARD,
            fg=BLUE
        )

        self.rate_label.pack(pady=3)

        self.updated_label = tk.Label(
            container,
            text="",
            font=("Segoe UI", 10),
            bg=CARD,
            fg=GRAY
        )

        self.updated_label.pack(pady=3)

        self.status_label = tk.Label(
            container,
            text="Ready to convert",
            font=("Segoe UI", 11),
            bg=CARD,
            fg=GREEN
        )

        self.status_label.pack(pady=3)

        # Conversion history
        history_header = tk.Frame(
            self.root,
            bg=BG
        )

        history_header.pack(
            fill="x",
            padx=35,
            pady=5
        )

        tk.Label(
            history_header,
            text="Conversion History",
            font=("Segoe UI", 15, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(side="left")

        tk.Button(
            history_header,
            text="Clear History",
            command=self.clear_history,
            bg="#475569",
            fg=WHITE,
            relief="flat",
            font=("Segoe UI", 10),
            padx=10,
            pady=5
        ).pack(side="right")

        history_frame = tk.Frame(
            self.root,
            bg=CARD
        )

        history_frame.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=5
        )

        self.history = tk.Listbox(
            history_frame,
            font=("Segoe UI", 11),
            bg=CARD,
            fg=WHITE,
            relief="flat",
            height=3,
            highlightthickness=0
        )

        scrollbar = ttk.Scrollbar(
            history_frame,
            orient="vertical",
            command=self.history.yview
        )

        self.history.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(side="right", fill="y")

        self.history.pack(
            side="left",
            fill="both",
            expand=True
        )

        tk.Label(
            self.root,
            text="Rates provided by open.er-api.com",
            font=("Segoe UI", 9),
            bg=BG,
            fg=GRAY
        ).pack(pady=2)

    def swap_currencies(self):

        source = self.from_currency.get()
        target = self.to_currency.get()

        self.from_currency.set(target)
        self.to_currency.set(source)

        self.result_label.config(text="0.00")
        self.rate_label.config(text="Click Convert Currency")
        self.updated_label.config(text="")

    def start_conversion(self):

        try:

            amount = float(
                self.amount_entry.get().strip()
            )

            if not math.isfinite(amount) or amount <= 0:
                raise ValueError

        except ValueError:

            messagebox.showwarning(
                "Invalid Amount",
                "Please enter a valid amount greater than zero."
            )

            return

        source = self.from_currency.get()
        target = self.to_currency.get()

        self.set_busy(True)

        self.status_label.config(
            text="Fetching latest exchange rates...",
            fg=BLUE
        )

        threading.Thread(
            target=self.fetch_rates,
            args=(amount, source, target),
            daemon=True
        ).start()

    def set_busy(self, busy):

        state = "disabled" if busy else "normal"

        self.convert_button.config(state=state)
        self.swap_button.config(state=state)
        self.reset_button.config(state=state)
        self.amount_entry.config(state=state)

        self.from_box.config(
            state="disabled" if busy else "readonly"
        )

        self.to_box.config(
            state="disabled" if busy else "readonly"
        )

    def fetch_rates(self, amount, source, target):

        try:

            url = (
                f"https://open.er-api.com/v6/latest/{source}"
            )

            response = requests.get(
                url,
                timeout=15
            )

            response.raise_for_status()

            data = response.json()

            if data.get("result") != "success":
                raise ValueError(
                    "Unable to retrieve exchange rates."
                )

            rates = data.get("rates", {})

            if target not in rates:
                raise ValueError(
                    "Selected currency is unavailable."
                )

            rate = float(rates[target])

            converted_amount = amount * rate

            if not math.isfinite(converted_amount):
                raise ValueError(
                    "The entered amount is too large."
                )

            updated = data.get(
                "time_last_update_utc",
                "Unavailable"
            )

            self.root.after(
                0,
                self.display_result,
                amount,
                source,
                target,
                rate,
                converted_amount,
                updated
            )

        except requests.exceptions.Timeout:

            self.root.after(
                0,
                self.show_error,
                "Connection timed out. Please try again."
            )

        except requests.exceptions.ConnectionError:

            self.root.after(
                0,
                self.show_error,
                "Check your internet connection."
            )

        except Exception as error:

            self.root.after(
                0,
                self.show_error,
                str(error)
            )

    def display_result(
        self,
        amount,
        source,
        target,
        rate,
        converted_amount,
        updated
    ):

        self.set_busy(False)

        self.result_label.config(
            text=f"{converted_amount:,.2f} {target}"
        )

        self.rate_label.config(
            text=f"1 {source} = {rate:.6f} {target}"
        )

        self.updated_label.config(
            text=f"Rates updated: {updated}"
        )

        self.status_label.config(
            text="Conversion completed successfully",
            fg=GREEN
        )

        current_time = datetime.now().strftime(
            "%d-%m-%Y %I:%M %p"
        )

        self.history.insert(
            0,
            f"{amount:,.2f} {source} = "
            f"{converted_amount:,.2f} {target}"
            f"   |   {current_time}"
        )

    def show_error(self, error):

        self.set_busy(False)

        self.status_label.config(
            text="Conversion failed",
            fg="#F87171"
        )

        messagebox.showerror(
            "Currency Conversion Error",
            error
        )

    def reset_fields(self):

        self.amount_entry.delete(0, tk.END)
        self.amount_entry.insert(0, "100")

        self.from_currency.set("USD")
        self.to_currency.set("INR")

        self.result_label.config(text="0.00")

        self.rate_label.config(
            text="Exchange rate will appear here"
        )

        self.updated_label.config(text="")

        self.status_label.config(
            text="Ready to convert",
            fg=GREEN
        )

    def clear_history(self):

        self.history.delete(0, tk.END)

        self.status_label.config(
            text="Conversion history cleared",
            fg=GREEN
        )


if __name__ == "__main__":

    root = tk.Tk()
    app = CurrencyMaster(root)
    root.mainloop()
