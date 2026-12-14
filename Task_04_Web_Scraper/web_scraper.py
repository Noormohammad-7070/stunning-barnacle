
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkinter.scrolledtext import ScrolledText
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import threading
from pathlib import Path

BG = "#0F172A"
CARD = "#1E293B"
WHITE = "#FFFFFF"
GRAY = "#94A3B8"
BLUE = "#38BDF8"
GREEN = "#4ADE80"


class WebMaster:

    def __init__(self, root):
        self.root = root
        self.root.title("WebMaster - Web Scraping Tool")
        self.root.geometry("1100x750")
        self.root.minsize(800, 550)
        self.root.state("zoomed")
        self.root.configure(bg=BG)

        self.results = ""
        self.create_ui()

    def create_ui(self):

        tk.Label(
            self.root,
            text="WebMaster",
            font=("Segoe UI", 30, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(pady=(10, 0))

        tk.Label(
            self.root,
            text="Explore. Extract. Analyze.",
            font=("Segoe UI", 12),
            bg=BG,
            fg=GRAY
        ).pack(pady=(0, 15))

        # URL input section
        input_frame = tk.Frame(
            self.root,
            bg=CARD,
            padx=20,
            pady=15
        )

        input_frame.pack(
            fill="x",
            padx=25,
            pady=5
        )

        tk.Label(
            input_frame,
            text="Website URL",
            font=("Segoe UI", 12, "bold"),
            bg=CARD,
            fg=WHITE
        ).pack(anchor="w")

        self.url_entry = tk.Entry(
            input_frame,
            font=("Segoe UI", 14),
            bg="#334155",
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat"
        )

        self.url_entry.pack(
            fill="x",
            ipady=9,
            pady=8
        )

        self.url_entry.insert(
            0, "https://quotes.toscrape.com/"
        )

        # Extraction options
        option_frame = tk.Frame(
            input_frame,
            bg=CARD
        )

        option_frame.pack(fill="x", pady=5)

        tk.Label(
            option_frame,
            text="Extract Data:",
            font=("Segoe UI", 11, "bold"),
            bg=CARD,
            fg=WHITE
        ).pack(side="left", padx=5)

        self.data_type = tk.StringVar(
            value="Headlines"
        )

        options = ttk.Combobox(
            option_frame,
            textvariable=self.data_type,
            values=[
                "Headlines",
                "Website Title",
                "Links",
                "Paragraphs",
                "Quotes",
                "All Data"
            ],
            state="readonly",
            font=("Segoe UI", 11),
            width=20
        )

        options.pack(side="left", padx=10)

        # Buttons
        button_frame = tk.Frame(
            self.root,
            bg=BG
        )

        button_frame.pack(
            fill="x",
            padx=25,
            pady=10
        )

        self.scrape_button = self.create_button(
            button_frame,
            "Start Scraping",
            self.start_scraping,
            "#2563EB"
        )

        self.create_button(
            button_frame,
            "Export Results",
            self.export_results,
            "#16A34A"
        )

        self.create_button(
            button_frame,
            "Clear Results",
            self.clear_results,
            "#DC2626"
        )

        # Footer
        tk.Label(
            self.root,
            text="Python Development Internship | Noor Mohammad",
            font=("Segoe UI", 10),
            bg=BG,
            fg=GRAY
        ).pack(side="bottom", pady=8)

        # Status bar
        status_frame = tk.Frame(
            self.root,
            bg=CARD
        )

        status_frame.pack(
            side="bottom",
            fill="x",
            padx=25,
            pady=5
        )

        self.status_label = tk.Label(
            status_frame,
            text="Ready to scrape",
            font=("Segoe UI", 11),
            bg=CARD,
            fg=GREEN
        )

        self.status_label.pack(
            side="left",
            padx=12,
            pady=8
        )

        self.count_label = tk.Label(
            status_frame,
            text="Items Extracted: 0",
            font=("Segoe UI", 11),
            bg=CARD,
            fg=WHITE
        )

        self.count_label.pack(
            side="right",
            padx=12
        )

        # Progress bar
        self.progress = ttk.Progressbar(
            self.root,
            mode="indeterminate"
        )

        self.progress.pack(
            fill="x",
            padx=25,
            pady=5
        )

        # Result heading
        tk.Label(
            self.root,
            text="Extracted Results",
            font=("Segoe UI", 15, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(anchor="w", padx=25, pady=5)

        # Result display
        self.output = ScrolledText(
            self.root,
            font=("Consolas", 12),
            bg=CARD,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            wrap="word",
            padx=15,
            pady=15
        )

        self.output.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=5
        )

        self.output.config(state="disabled")

    def create_button(
        self, parent, text, command, color
    ):

        button = tk.Button(
            parent,
            text=text,
            command=command,
            font=("Segoe UI", 12, "bold"),
            bg=color,
            fg=WHITE,
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=9
        )

        button.pack(side="left", padx=5)

        return button

    def start_scraping(self):

        url = self.url_entry.get().strip()

        if not url:

            messagebox.showwarning(
                "URL Required",
                "Please enter a website URL."
            )

            return

        if not url.startswith(
            ("http://", "https://")
        ):
            url = "https://" + url

        parsed_url = urlparse(url)

        if not parsed_url.hostname:

            messagebox.showwarning(
                "Invalid URL",
                "Please enter a valid website URL."
            )

            return

        selected_type = self.data_type.get()

        self.scrape_button.config(state="disabled")

        self.status_label.config(
            text="Scraping website...",
            fg=BLUE
        )

        self.progress.start(10)

        threading.Thread(
            target=self.scrape_website,
            args=(url, selected_type),
            daemon=True
        ).start()

    def scrape_website(self, url, selected_type):

        try:

            headers = {
                "User-Agent": "WebMaster-Educational-Scraper/1.0"
            }

            response = requests.get(
                url,
                headers=headers,
                timeout=20
            )

            response.raise_for_status()

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            results = []

            # Website title
            if selected_type in [
                "Website Title", "All Data"
            ]:

                if soup.title:

                    results.append(
                        "TITLE: " +
                        soup.title.get_text(strip=True)
                    )

            # Headlines
            if selected_type in [
                "Headlines", "All Data"
            ]:

                for heading in soup.find_all(
                    ["h1", "h2", "h3"]
                ):

                    text = heading.get_text(
                        " ", strip=True
                    )

                    if text:
                        results.append(
                            "HEADLINE: " + text
                        )

            # Website links
            if selected_type in [
                "Links", "All Data"
            ]:

                for link in soup.find_all(
                    "a", href=True
                ):

                    text = link.get_text(
                        " ", strip=True
                    )

                    href = urljoin(
                        response.url, link["href"]
                    )

                    if href.startswith(
                        ("http://", "https://")
                    ):

                        results.append(
                            f"LINK: {text or 'Unnamed'}\n"
                            f"URL: {href}"
                        )

            # Paragraphs
            if selected_type in [
                "Paragraphs", "All Data"
            ]:

                for paragraph in soup.find_all("p"):

                    text = paragraph.get_text(
                        " ", strip=True
                    )

                    if text:
                        results.append(
                            "PARAGRAPH: " + text
                        )

            # Quotes and authors
            if selected_type in [
                "Quotes", "All Data"
            ]:

                for quote in soup.select(".quote"):

                    text = quote.select_one(".text")
                    author = quote.select_one(".author")

                    if text:

                        quote_text = text.get_text(
                            strip=True
                        )

                        author_name = (
                            author.get_text(strip=True)
                            if author else "Unknown"
                        )

                        results.append(
                            f"QUOTE: {quote_text}\n"
                            f"AUTHOR: {author_name}"
                        )

            # Remove duplicate results
            results = list(dict.fromkeys(results))

            self.root.after(
                0,
                self.display_results,
                results,
                response.url,
                selected_type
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
                "Unable to connect. Check your internet connection."
            )

        except requests.exceptions.HTTPError as error:

            self.root.after(
                0,
                self.show_error,
                f"Website returned an HTTP error:\n{error}"
            )

        except Exception as error:

            self.root.after(
                0,
                self.show_error,
                str(error)
            )

    def display_results(
        self, results, url, selected_type
    ):

        self.progress.stop()

        self.scrape_button.config(state="normal")

        content = (
            "WEB SCRAPING REPORT\n"
            + "=" * 60 + "\n"
            + f"Website: {url}\n"
            + f"Data Type: {selected_type}\n"
            + f"Total Items: {len(results)}\n"
            + "=" * 60 + "\n\n"
        )

        if results:

            for index, item in enumerate(
                results, start=1
            ):

                content += (
                    f"{index}. {item}\n\n"
                )

        else:

            content += (
                "No matching data found on this page.\n"
                "Try another extraction option."
            )

        self.results = content

        self.output.config(state="normal")
        self.output.delete("1.0", tk.END)
        self.output.insert("1.0", content)
        self.output.config(state="disabled")

        self.status_label.config(
            text="Scraping completed successfully",
            fg=GREEN
        )

        self.count_label.config(
            text=f"Items Extracted: {len(results)}"
        )

    def show_error(self, error):

        self.progress.stop()

        self.scrape_button.config(state="normal")

        self.status_label.config(
            text="Scraping failed",
            fg="#F87171"
        )

        messagebox.showerror(
            "Scraping Error",
            error
        )

    def export_results(self):

        if not self.results:

            messagebox.showwarning(
                "No Results",
                "Scrape a website before exporting."
            )

            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            initialfile="scraping_results.txt",
            filetypes=[
                ("Text Files", "*.txt")
            ]
        )

        if not file_path:
            return

        try:

            Path(file_path).write_text(
                self.results,
                encoding="utf-8"
            )

            self.status_label.config(
                text="Results exported successfully",
                fg=GREEN
            )

            messagebox.showinfo(
                "Export Successful",
                "Scraped data saved successfully!"
            )

        except (OSError, UnicodeError) as error:

            messagebox.showerror(
                "Export Error",
                str(error)
            )

    def clear_results(self):

        self.results = ""

        self.output.config(state="normal")
        self.output.delete("1.0", tk.END)
        self.output.config(state="disabled")

        self.count_label.config(
            text="Items Extracted: 0"
        )

        self.status_label.config(
            text="Results cleared",
            fg=GREEN
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = WebMaster(root)
    root.mainloop()
