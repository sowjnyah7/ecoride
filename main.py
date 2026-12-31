import tkinter as tk
from tkinter import messagebox

from A import BikeInventory
from B import RentalService
from C import RentalAnalytics
from D import DataManager


class EcoRideApp:
    def __init__(self, root):
        self.root = root
        self.root.title("EcoRide Bike Rental System")
        self.root.geometry("950x620")

        # Create objects from our modules
        self.inventory = BikeInventory()
        self.rental_service = RentalService(self.inventory)
        self.analytics = RentalAnalytics(self.inventory, self.rental_service)
        self.data_manager = DataManager(self.inventory, self.rental_service)
        self.data_manager.load_all()

        # Simple top navigation buttons
        nav = tk.Frame(root, bg="#e8f5e9", pady=8)
        nav.pack(fill="x")
        tk.Button(nav, text="A. Bike Inventory", width=18, command=self.show_bikes).pack(side="left", padx=6)
        tk.Button(nav, text="B. Rental Processing", width=18, command=self.show_rentals).pack(side="left", padx=6)
        tk.Button(nav, text="C. Analytics", width=18, command=self.show_analytics).pack(side="left", padx=6)
        tk.Button(nav, text="D. Reports & Data", width=18, command=self.show_reports).pack(side="left", padx=6)

        # Container frame where screens swap
        self.content = tk.Frame(root, padx=15, pady=15)
        self.content.pack(fill="both", expand=True)

        self.show_bikes()

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    # ---------- SCREEN A: BIKE INVENTORY ----------
    def show_bikes(self):
        self.clear_content()
        tk.Label(self.content, text="Bike Inventory Management", font=("Arial", 14, "bold")).pack(anchor="w")

        form = tk.Frame(self.content, pady=8)
        form.pack(fill="x")

        tk.Label(form, text="Bike ID:").grid(row=0, column=0)
        e_id = tk.Entry(form, width=12)
        e_id.grid(row=0, column=1, padx=4)

        tk.Label(form, text="Model:").grid(row=0, column=2)
        e_model = tk.Entry(form, width=15)
        e_model.grid(row=0, column=3, padx=4)

        tk.Label(form, text="Type:").grid(row=0, column=4)
        e_type = tk.Entry(form, width=12)
        e_type.grid(row=0, column=5, padx=4)

        tk.Label(form, text="Price/Hr:").grid(row=0, column=6)
        e_price = tk.Entry(form, width=10)
        e_price.grid(row=0, column=7, padx=4)

        tk.Label(form, text="Status:").grid(row=0, column=8)
        e_status = tk.Entry(form, width=12)
        e_status.insert(0, "Available")
        e_status.grid(row=0, column=9, padx=4)

        listbox = tk.Listbox(self.content, width=100, height=15, font=("Courier", 10))
        listbox.pack(fill="both", expand=True, pady=8)

        def refresh(bikes):
            listbox.delete(0, "end")
            for b in bikes:
                line = f"{b['bike_id']} | {b['model']} | {b['type']} | Rs.{b['price']}/hr | {b['status']}"
                listbox.insert("end", line)

        def add():
            ok, msg = self.inventory.add_bike(e_id.get(), e_model.get(), e_type.get(), e_price.get(), e_status.get())
            messagebox.showinfo("Info", msg)
            if ok:
                self.data_manager.save_bikes()
                refresh(self.inventory.get_all_bikes())

        def update():
            ok, msg = self.inventory.update_bike(e_id.get(), e_model.get(), e_type.get(), e_price.get(), e_status.get())
            messagebox.showinfo("Info", msg)
            if ok:
                self.data_manager.save_bikes()
                refresh(self.inventory.get_all_bikes())

        def search():
            refresh(self.inventory.search_bikes(e_search.get()))

        def show_type_summary():
            counts = self.inventory.get_type_availability()
            msg = "\n".join([f"{t}: {c['Available']} Available, {c['Unavailable']} Unavailable" for t, c in counts.items()])
            messagebox.showinfo("Type-wise Availability", msg if msg else "No bikes found.")

        btns = tk.Frame(self.content)
        btns.pack(fill="x")
        tk.Button(btns, text="Add Bike", command=add).pack(side="left", padx=4)
        tk.Button(btns, text="Update Bike", command=update).pack(side="left", padx=4)
        tk.Button(btns, text="Show All", command=lambda: refresh(self.inventory.get_all_bikes())).pack(side="left", padx=4)
        tk.Button(btns, text="Unavailable Only", command=lambda: refresh(self.inventory.get_unavailable_bikes())).pack(side="left", padx=4)
        tk.Button(btns, text="Type Availability", command=show_type_summary).pack(side="left", padx=4)

        search_bar = tk.Frame(self.content, pady=6)
        search_bar.pack(fill="x")
        tk.Label(search_bar, text="Search ID/Model:").pack(side="left")
        e_search = tk.Entry(search_bar, width=25)
        e_search.pack(side="left", padx=6)
        tk.Button(search_bar, text="Search", command=search).pack(side="left")

        refresh(self.inventory.get_all_bikes())

    # ---------- SCREEN B: RENTAL PROCESSING ----------
    def show_rentals(self):
        self.clear_content()
        tk.Label(self.content, text="Customer Registration & Rental Processing", font=("Arial", 14, "bold")).pack(anchor="w")

        top = tk.Frame(self.content, pady=8)
        top.pack(fill="x")

        # Customer Form
        cf = tk.LabelFrame(top, text="Register Customer", padx=10, pady=6)
        cf.pack(side="left", fill="x", expand=True, padx=(0, 8))
        tk.Label(cf, text="Cust ID:").grid(row=0, column=0)
        c_id = tk.Entry(cf); c_id.grid(row=0, column=1)
        tk.Label(cf, text="Name:").grid(row=1, column=0)
        c_name = tk.Entry(cf); c_name.grid(row=1, column=1)
        tk.Label(cf, text="Phone:").grid(row=2, column=0)
        c_phone = tk.Entry(cf); c_phone.grid(row=2, column=1)

        def reg_cust():
            ok, msg = self.rental_service.register_customer(c_id.get(), c_name.get(), c_phone.get())
            messagebox.showinfo("Info", msg)
            if ok:
                self.data_manager.save_customers()

        tk.Button(cf, text="Register", command=reg_cust).grid(row=3, column=0, columnspan=2, pady=6)

        # Booking Form
        bf = tk.LabelFrame(top, text="Create / Manage Booking", padx=10, pady=6)
        bf.pack(side="left", fill="x", expand=True)
        tk.Label(bf, text="Booking ID:").grid(row=0, column=0)
        b_id = tk.Entry(bf); b_id.grid(row=0, column=1)
        tk.Label(bf, text="Cust ID:").grid(row=1, column=0)
        b_cust = tk.Entry(bf); b_cust.grid(row=1, column=1)
        tk.Label(bf, text="Bike ID:").grid(row=2, column=0)
        b_bike = tk.Entry(bf); b_bike.grid(row=2, column=1)
        tk.Label(bf, text="Start (YYYY-MM-DD HH:MM):").grid(row=3, column=0)
        b_start = tk.Entry(bf); b_start.insert(0, "2026-12-23 10:00"); b_start.grid(row=3, column=1)
        tk.Label(bf, text="Hours:").grid(row=4, column=0)
        b_hrs = tk.Entry(bf); b_hrs.insert(0, "2"); b_hrs.grid(row=4, column=1)

        listbox = tk.Listbox(self.content, width=100, height=12, font=("Courier", 10))
        listbox.pack(fill="both", expand=True, pady=8)

        def refresh_rentals():
            listbox.delete(0, "end")
            for r in self.rental_service.rentals:
                line = f"{r['booking_id']} | Cust:{r['customer_id']} | Bike:{r['bike_id']} | {r['start_time']} | {r['hours']}h | Rs.{r['charge']} | {r['status']}"
                listbox.insert("end", line)

        def book():
            ok, msg = self.rental_service.create_booking(b_id.get(), b_cust.get(), b_bike.get(), b_start.get(), b_hrs.get())
            messagebox.showinfo("Info", msg)
            if ok:
                self.data_manager.save_all()
                refresh_rentals()

        def cancel():
            ok, msg = self.rental_service.cancel_booking(b_id.get())
            messagebox.showinfo("Info", msg)
            if ok:
                self.data_manager.save_all()
                refresh_rentals()

        def complete():
            ok, msg = self.rental_service.complete_rental(b_id.get())
            messagebox.showinfo("Info", msg)
            if ok:
                self.data_manager.save_all()
                refresh_rentals()

        b_btns = tk.Frame(bf)
        b_btns.grid(row=5, column=0, columnspan=2, pady=6)
        tk.Button(b_btns, text="Book", command=book).pack(side="left", padx=3)
        tk.Button(b_btns, text="Complete", command=complete).pack(side="left", padx=3)
        tk.Button(b_btns, text="Cancel", command=cancel).pack(side="left", padx=3)

        refresh_rentals()

    # ---------- SCREEN C: ANALYTICS ----------
    def show_analytics(self):
        self.clear_content()
        tk.Label(self.content, text="Rental Analytics", font=("Arial", 14, "bold")).pack(anchor="w")
        text = tk.Text(self.content, font=("Courier", 11), padx=10, pady=10)
        text.pack(fill="both", expand=True, pady=8)
        text.insert("1.0", self.analytics.get_summary_text())

    # ---------- SCREEN D: REPORTS & DATA ----------
    def show_reports(self):
        self.clear_content()
        tk.Label(self.content, text="Reports & Data Management", font=("Arial", 14, "bold")).pack(anchor="w")

        bar = tk.Frame(self.content, pady=8)
        bar.pack(fill="x")
        tk.Button(bar, text="Save All Data", command=lambda: (self.data_manager.save_all(), messagebox.showinfo("Saved", "All files saved."))).pack(side="left", padx=4)
        tk.Button(bar, text="Load Saved Data", command=lambda: (self.data_manager.load_all(), messagebox.showinfo("Loaded", "All files loaded."))).pack(side="left", padx=4)

        tk.Label(bar, text="Month (YYYY-MM):").pack(side="left", padx=(20, 4))
        e_month = tk.Entry(bar, width=12)
        e_month.insert(0, "2026-12")
        e_month.pack(side="left")

        text = tk.Text(self.content, font=("Courier", 10), padx=10, pady=10)
        text.pack(fill="both", expand=True, pady=8)

        def gen_report():
            text.delete("1.0", "end")
            text.insert("1.0", self.data_manager.generate_monthly_report(e_month.get()))

        tk.Button(bar, text="Generate Monthly Report", command=gen_report).pack(side="left", padx=6)


if __name__ == "__main__":
    root = tk.Tk()
    app = EcoRideApp(root)
    root.mainloop()
