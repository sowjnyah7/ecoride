class RentalService:
    def __init__(self, inventory):
        self.inventory = inventory
        self.customers = []
        self.rentals = []

    def register_customer(self, cust_id, name, phone):
        for c in self.customers:
            if c["customer_id"] == cust_id:
                return False, "Customer ID already exists."
        self.customers.append({
            "customer_id": cust_id,
            "name": name,
            "phone": phone
        })
        return True, "Customer registered."

    def find_customer(self, cust_id):
        for c in self.customers:
            if c["customer_id"] == cust_id:
                return c
        return None

    def calculate_charge(self, price_per_hour, hours):
        return round(price_per_hour * hours, 2)

    def create_booking(self, booking_id, cust_id, bike_id, start_time, hours):
        for r in self.rentals:
            if r["booking_id"] == booking_id:
                return False, "Booking ID already exists."
        if self.find_customer(cust_id) is None:
            return False, "Customer ID not found."
        bike = self.inventory.find_bike(bike_id)
        if bike is None:
            return False, "Bike ID not found."
        if bike["status"] != "Available":
            return False, "Bike is not available (" + bike["status"] + ")."

        hours = float(hours)
        charge = self.calculate_charge(bike["price"], hours)
        bike["status"] = "Rented"

        self.rentals.append({
            "booking_id": booking_id,
            "customer_id": cust_id,
            "bike_id": bike_id,
            "start_time": start_time,
            "hours": hours,
            "charge": charge,
            "status": "Active"
        })
        return True, "Booking created! Charge: Rs. " + str(charge)

    def cancel_booking(self, booking_id):
        for r in self.rentals:
            if r["booking_id"] == booking_id and r["status"] == "Active":
                r["status"] = "Cancelled"
                bike = self.inventory.find_bike(r["bike_id"])
                if bike:
                    bike["status"] = "Available"
                return True, "Booking cancelled."
        return False, "Active booking not found."

    def complete_rental(self, booking_id):
        for r in self.rentals:
            if r["booking_id"] == booking_id and r["status"] == "Active":
                r["status"] = "Completed"
                bike = self.inventory.find_bike(r["bike_id"])
                if bike:
                    bike["status"] = "Available"
                return True, "Rental completed. Bike is now Available."
        return False, "Active booking not found."