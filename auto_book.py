import time
import threading
from tkinter import *
from tkinter import messagebox
from playwright.sync_api import sync_playwright

# --------------- SETTINGS ---------------
CITY_FILTER = "Maastricht"  # Default city filter
BUILDING_FILTER = None      # Optional building name
INTERVAL_SECONDS = 5        # Check interval in seconds

def fetch_rooms_playwright(email, password, city_filter, building_filter, interval, gui_callback=None):
    def job(page):
        # Build URL for available residences (adjust filters as needed)
        url = f"https://holland2stay.com/residences?page=1&city%5Bfilter%5D=Maastricht%2C6090"
        page.goto(url)
        page.wait_for_selector('.residence_block', timeout=20000)
        found = False
        cards = page.query_selector_all('.residence_block')
        for card in cards:
            book_direct_btn = card.query_selector('text="Book directly"')
            if book_direct_btn:
                book_direct_btn.click()
                print("🔄 Clicked into detail page")
                try:
                    page.wait_for_selector("button.booking_btn", timeout=15000)
                    print("✅ Book button appeared")
                    btn = page.query_selector("button.booking_btn")
                    if btn and btn.is_enabled():
                        print("▶️ Clicking book button...")
                        btn.click()
                        page.wait_for_selector('.modal-dialog', timeout=10000)
                        print("📦 Booking modal is visible")
                        confirm_btn = page.query_selector('.modal-dialog button[type=submit]')
                        if confirm_btn:
                            confirm_btn.click()
                            print("🎯 Confirm booking button clicked!")
                        else:
                            print("⚠️ Confirm button not found in modal")
                        msg = "✅ Room detail reached and booking attempted"
                        if gui_callback: gui_callback(msg)
                        found = True
                        break
                    else:
                        print("⚠️ Book button is not clickable or not enabled")
                except Exception as e:
                    print("❌ Failed to find or click Book button:", e)
                    print("🔎 Current URL:", page.url)
                    print("📄 Partial HTML:\n", page.content()[:2000])
                page.go_back()
                page.wait_for_selector('.residence_block', timeout=10000)
        if not found:
            msg = "🔍 No available rooms right now."
            print(msg)
            if gui_callback: gui_callback(msg)

    def loop():
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            page = browser.new_page()
            # Perform login
            page.goto("https://tenant.holland2stay.com")
            page.fill('input[type="email"]', email)
            page.fill('input[type="password"]', password)
            page.click("button[type=submit]")
            page.wait_for_load_state("networkidle")
            print("🔑 Logged in successfully")
            while True:
                job(page)
                time.sleep(interval)
            browser.close()
    threading.Thread(target=loop, daemon=True).start()

# --------------- GUI VERSION ---------------
def run_gui():
    def gui_callback(msg):
        result_text.config(state=NORMAL)
        result_text.insert(END, msg + "\n")
        result_text.see(END)
        result_text.config(state=DISABLED)

    def start_job():
        email = email_entry.get()
        password = password_entry.get()
        city = city_entry.get() or CITY_FILTER
        building = building_entry.get() or BUILDING_FILTER
        interval = int(interval_entry.get() or INTERVAL_SECONDS)
        if not email or not password:
            messagebox.showerror("Error", "Email and password required")
            return
        messagebox.showinfo("Started", "Auto-booking process started")
        fetch_rooms_playwright(email, password, city, building, interval, gui_callback)

    root = Tk()
    root.title("Holland2Stay Auto Booker")
    root.geometry("500x400")

    Label(root, text="Email:").pack()
    email_entry = Entry(root, width=40)
    email_entry.pack()

    Label(root, text="Password:").pack()
    password_entry = Entry(root, show="*", width=40)
    password_entry.pack()

    Label(root, text="City (optional):").pack()
    city_entry = Entry(root, width=40)
    city_entry.pack()

    Label(root, text="Building name (optional):").pack()
    building_entry = Entry(root, width=40)
    building_entry.pack()

    Label(root, text="Check interval in seconds (default 5):").pack()
    interval_entry = Entry(root, width=40)
    interval_entry.pack()

    Button(root, text="Start Auto Booking", command=start_job, bg="green", fg="white").pack(pady=10)

    result_text = Text(root, height=10, state=DISABLED)
    result_text.pack(fill=BOTH, expand=True)

    root.mainloop()

# --------------- MAIN SWITCH ---------------
if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == 'gui':
        run_gui()
    else:
        # Manual mode — modify your credentials before use
        EMAIL = "uremail@email.com"
        PASSWORD = "password"
        fetch_rooms_playwright(EMAIL, PASSWORD, CITY_FILTER, BUILDING_FILTER, INTERVAL_SECONDS)
        while True:
            time.sleep(60)
