class RentalAnalytics:
    def __init__(self, inventory, rental_service):
        self.inventory = inventory
        self.rental_service = rental_service

    def get_summary_text(self):
        valid = []
        for r in self.rental_service.rentals:
            if r["status"] != "Cancelled":
                valid.append(r)

        if len(valid) == 0:
            return "No rental records yet."

        total_rev = 0
        total_hours = 0
        bike_counts = {}
        cat_counts = {}
        cust_counts = {}
        monthly = {}

        for r in valid:
            total_rev += r["charge"]
            total_hours += r["hours"]

            bid = r["bike_id"]
            bike_counts[bid] = bike_counts.get(bid, 0) + 1

            bike = self.inventory.find_bike(bid)
            if bike:
                t = bike["type"]
                cat_counts[t] = cat_counts.get(t, 0) + 1

            cid = r["customer_id"]
            cust_counts[cid] = cust_counts.get(cid, 0) + 1

            month = r["start_time"][:7]  # YYYY-MM
            if month not in monthly:
                monthly[month] = {"count": 0, "revenue": 0}
            monthly[month]["count"] += 1
            monthly[month]["revenue"] += r["charge"]

        avg_hours = round(total_hours / len(valid), 2)

        # Sort bikes to get top 3
        top_bikes = sorted(bike_counts.items(), key=lambda x: x[1], reverse=True)[:3]
        # Most popular category
        pop_cat = max(cat_counts.items(), key=lambda x: x[1]) if cat_counts else ("N/A", 0)
        # Frequent customers
        top_custs = sorted(cust_counts.items(), key=lambda x: x[1], reverse=True)

        lines = []
        lines.append("=== ECORIDE ANALYTICS ===")
        lines.append("Total Valid Rentals : " + str(len(valid)))
        lines.append("Total Revenue       : Rs. " + str(round(total_rev, 2)))
        lines.append("Avg Rental Duration : " + str(avg_hours) + " hrs")
        lines.append("Popular Category    : " + pop_cat[0] + " (" + str(pop_cat[1]) + " rentals)")
        lines.append("")
        lines.append("Top 3 Most Rented Bikes:")
        for bid, cnt in top_bikes:
            lines.append("  - " + bid + ": " + str(cnt) + " rental(s)")
        lines.append("")
        lines.append("Frequent Customers:")
        for cid, cnt in top_custs:
            lines.append("  - " + cid + ": " + str(cnt) + " rental(s)")
        lines.append("")
        lines.append("Monthly Statistics:")
        for m in sorted(monthly.keys()):
            lines.append("  - " + m + ": " + str(monthly[m]["count"]) + " rentals, Rs. " + str(round(monthly[m]["revenue"], 2)))

        return "\n".join(lines)