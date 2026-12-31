class BikeInventory:
    def __init__(self):
        self.bikes = []  # List of dictionaries

    def add_bike(self, bike_id, model, bike_type, price, status):
        for b in self.bikes:
            if b["bike_id"] == bike_id:
                return False, "Bike ID already exists."
        bike = {
            "bike_id": bike_id,
            "model": model,
            "type": bike_type.strip().title(),
            "price": float(price),
            "status": status
        }
        self.bikes.append(bike)
        return True, "Bike added successfully."

    def get_all_bikes(self):
        return self.bikes

    def find_bike(self, bike_id):
        for b in self.bikes:
            if b["bike_id"] == bike_id:
                return b
        return None

    def search_bikes(self, keyword):
        keyword = keyword.lower()
        results = []
        for b in self.bikes:
            if keyword in b["bike_id"].lower() or keyword in b["model"].lower():
                results.append(b)
        return results

    def update_bike(self, bike_id, model, bike_type, price, status):
        bike = self.find_bike(bike_id)
        if bike is None:
            return False, "Bike ID not found."
        bike["model"] = model
        bike["type"] = bike_type.strip().title()
        bike["price"] = float(price)
        bike["status"] = status
        return True, "Bike updated successfully."

    def get_unavailable_bikes(self):
        result = []
        for b in self.bikes:
            if b["status"] != "Available":
                result.append(b)
        return result

    def get_type_availability(self):
        counts = {}
        for b in self.bikes:
            t = b["type"]
            if t not in counts:
                counts[t] = {"Available": 0, "Unavailable": 0}
            if b["status"] == "Available":
                counts[t]["Available"] += 1
            else:
                counts[t]["Unavailable"] += 1
        return counts