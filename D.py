import csv
import json
import os


class DataManager:
    def __init__(self, inventory, rental_service):
        self.inventory = inventory
        self.rental_service = rental_service
        self.bikes_file = "bikes.csv"
        self.customers_file = "customers.json"
        self.rentals_file = "rentals.json"

    def save_bikes(self):
        with open(self.bikes_file, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["bike_id", "model", "type", "price", "status"])
            writer.writeheader()
            for b in self.inventory.bikes:
                writer.writerow(b)

    def save_customers(self):
        with open(self.customers_file, "w") as f:
            json.dump(self.rental_service.customers, f, indent=2)

    def save_rentals(self):
        with open(self.rentals_file, "w") as f:
            json.dump(self.rental_service.rentals, f, indent=2)

    def save_all(self):
        self.save_bikes()
        self.save_customers()
        self.save_rentals()

    def load_all(self):
        if os.path.exists(self.bikes_file):
            self.inventory.bikes = []
            with open(self.bikes_file, "r") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    row["price"] = float(row["price"])
                    self.inventory.bikes.append(row)

        if os.path.exists(self.customers_file):
            with open(self.customers_file, "r") as f:
                self.rental_service.customers = json.load(f)

        if os.path.exists(self.rentals_file):
            with open(self.rentals_file, "r") as f:
                self.rental_service.rentals = json.load(f)

    def generate_monthly_report(self, month):
        total = 0
        rev = 0
        lines = ["=== MONTHLY REPORT: " + month + " ==="]
        for r in self.rental_service.rentals:
            if r["start_time"].startswith(month):
                lines.append(
                    r["booking_id"] + " | Cust: " + r["customer_id"] +
                    " | Bike: " + r["bike_id"] + " | Rs. " + str(r["charge"]) +
                    " | " + r["status"]
                )
                if r["status"] != "Cancelled":
                    total += 1
                    rev += r["charge"]
        lines.append("-" * 40)
        lines.append("Valid Rentals: " + str(total))
        lines.append("Total Revenue: Rs. " + str(round(rev, 2)))
        return "\n".join(lines)