from datetime import datetime, timedelta
from src.config import get_supabase
from typing import List, Dict

class ReportingService:
    """Service to generate reports for sales and customers."""

    def __init__(self):
        self._sb = get_supabase()

    def top_selling_products(self, limit: int = 5) -> List[Dict]:
        """Return top selling products by total quantity."""
        resp = self._sb.table("order_items").select("product_id, quantity").execute()
        if not resp.data:
            return []

        # Aggregate quantity by product_id
        totals = {}
        for item in resp.data:
            pid = item["product_id"]
            qty = item["quantity"]
            totals[pid] = totals.get(pid, 0) + qty

        # Sort by quantity descending
        sorted_totals = sorted(totals.items(), key=lambda x: x[1], reverse=True)[:limit]

        # Fetch product names in a single query
        product_ids = [pid for pid, _ in sorted_totals]
        prod_resp = self._sb.table("products").select("prod_id, name").in_("prod_id", product_ids).execute()
        product_names = {p["prod_id"]: p["name"] for p in prod_resp.data} if prod_resp.data else {}

        result = []
        for pid, qty in sorted_totals:
            name = product_names.get(pid, f"Product {pid}")
            result.append({"prod_id": pid, "name": name, "total_sold": qty})

        return result

    def total_revenue_last_month(self) -> float:
        """Return total revenue in the last month."""
        today = datetime.utcnow()
        # Calculate the first day of the last month
        first_day_last_month = (today.replace(day=1) - timedelta(days=1)).replace(day=1)
        # Calculate the last day of the last month
        last_day_last_month = today.replace(day=1) - timedelta(days=1)

        resp = self._sb.table("orders").select("total_amount").gte("order_date", first_day_last_month.isoformat()).lte("order_date", last_day_last_month.isoformat()).execute()
        if not resp.data:
            return 0.0

        total = sum(float(o["total_amount"]) for o in resp.data)
        return total

    def orders_per_customer(self) -> List[Dict]:
        """Return total orders per customer."""
        resp = self._sb.table("orders").select("cust_id").execute()
        if not resp.data:
            return []

        counts = {}
        for order in resp.data:
            cid = order["cust_id"]
            counts[cid] = counts.get(cid, 0) + 1

        # Fetch customer names in a single query
        customer_ids = list(counts.keys())
        cust_resp = self._sb.table("customers").select("cust_id, name").in_("cust_id", customer_ids).execute()
        customer_names = {c["cust_id"]: c["name"] for c in cust_resp.data} if cust_resp.data else {}

        result = []
        for cid, count in counts.items():
            name = customer_names.get(cid, f"Customer {cid}")
            result.append({"cust_id": cid, "name": name, "total_orders": count})

        return result

    def frequent_customers(self, min_orders: int = 2) -> List[Dict]:
        """Return customers who placed more than min_orders orders."""
        all_customers = self.orders_per_customer()
        return [c for c in all_customers if c["total_orders"] > min_orders]