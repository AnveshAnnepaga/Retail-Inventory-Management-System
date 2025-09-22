import argparse
import json
from src.services.product_service import ProductService, ProductError
from src.dao.product_dao import ProductDAO
from src.services.customer_service import CustomerService, CustomerError
from src.services.order_service import OrderService, OrderError
from src.services.payment_service import PaymentService
from src.services.reporting_service import ReportingService


class RetailCLI:
    """CLI for retail management (products, customers, orders, payments, reporting)."""

    def __init__(self):
        self.product_service = ProductService()
        self.product_dao = ProductDAO()
        self.customer_service = CustomerService()
        self.order_service = OrderService()
        self.payment_service = PaymentService()
        self.reporting_service = ReportingService()

    # ---------------- Product Commands ----------------
    def cmd_product_add(self, args):
        try:
            p = self.product_service.add_product(
                args.name, args.sku, args.price, args.stock, args.category
            )
            print("Created product:")
            print(json.dumps(p, indent=2, default=str))
        except ProductError as e:
            print("Error:", e)

    def cmd_product_list(self, args):
        ps = self.product_dao.list_products(limit=100)
        print(json.dumps(ps, indent=2, default=str))

    # ---------------- Customer Commands ----------------
    def cmd_customer_add(self, args):
        try:
            c = self.customer_service.create_customer(
                args.name, args.email, args.phone, args.city
            )
            print("Created customer:")
            print(json.dumps(c, indent=2, default=str))
        except CustomerError as e:
            print("Error:", e)

    def cmd_customer_update(self, args):
        try:
            c = self.customer_service.update_customer(
                args.customer, phone=args.phone, city=args.city
            )
            print("Updated customer:")
            print(json.dumps(c, indent=2, default=str))
        except CustomerError as e:
            print("Error:", e)

    def cmd_customer_delete(self, args):
        try:
            c = self.customer_service.delete_customer(args.customer)
            print("Deleted customer:")
            print(json.dumps(c, indent=2, default=str))
        except CustomerError as e:
            print("Error:", e)

    def cmd_customer_list(self, args):
        cs = self.customer_service.list_customers()
        print(json.dumps(cs, indent=2, default=str))

    def cmd_customer_search(self, args):
        cs = self.customer_service.search_customers(email=args.email, city=args.city)
        print(json.dumps(cs, indent=2, default=str))

    # ---------------- Order Commands ----------------
    def cmd_order_create(self, args):
        items = []
        for item in args.item:
            try:
                pid, qty = item.split(":")
                items.append({"prod_id": int(pid), "quantity": int(qty)})
            except:
                print("Invalid item format:", item)
                return
        try:
            order = self.order_service.create_order(args.customer, items)
            print("Order created:")
            print(json.dumps(order, indent=2, default=str))
        except OrderError as e:
            print("Error:", e)

    def cmd_order_show(self, args):
        try:
            order = self.order_service.get_order_details(args.order)
            print(json.dumps(order, indent=2, default=str))
        except OrderError as e:
            print("Error:", e)

    def cmd_order_cancel(self, args):
        try:
            order = self.order_service.cancel_order(args.order)
            print("Order cancelled:")
            print(json.dumps(order, indent=2, default=str))
        except OrderError as e:
            print("Error:", e)

    def cmd_order_complete(self, args):
        try:
            order = self.order_service.complete_order(args.order)
            print("Order completed:")
            print(json.dumps(order, indent=2, default=str))
        except OrderError as e:
            print("Error:", e)

    # ---------------- Payment Commands ----------------
    def cmd_payment_process(self, args):
        try:
            payment = self.payment_service.process_payment(args.order, args.method)
            print("Payment processed:")
            print(json.dumps(payment, indent=2, default=str))
        except Exception as e:
            print("Error:", e)

    def cmd_payment_refund(self, args):
        try:
            payment = self.payment_service.refund_payment(args.order)
            print("Payment refunded:")
            print(json.dumps(payment, indent=2, default=str))
        except Exception as e:
            print("Error:", e)

    # ---------------- Reporting Commands ----------------
    def cmd_report_top_products(self, args):
        report = self.reporting_service.top_selling_products()
        print(json.dumps(report, indent=2, default=str))

    def cmd_report_revenue_last_month(self, args):
        report = self.reporting_service.total_revenue_last_month()
        print(json.dumps(report, indent=2, default=str))

    def cmd_report_orders_per_customer(self, args):
        report = self.reporting_service.orders_per_customer()
        print(json.dumps(report, indent=2, default=str))

    def cmd_report_frequent_customers(self, args):
        report = self.reporting_service.frequent_customers(min_orders=args.min_orders)
        print(json.dumps(report, indent=2, default=str))

    # ---------------- CLI Parser ----------------
    def build_parser(self):
        parser = argparse.ArgumentParser(prog="retail-cli")
        sub = parser.add_subparsers(dest="cmd")

        # --- Product Subcommands ---
        p_prod = sub.add_parser("product", help="product commands")
        pprod_sub = p_prod.add_subparsers(dest="action")
        addp = pprod_sub.add_parser("add")
        addp.add_argument("--name", required=True)
        addp.add_argument("--sku", required=True)
        addp.add_argument("--price", type=float, required=True)
        addp.add_argument("--stock", type=int, default=0)
        addp.add_argument("--category")
        addp.set_defaults(func=self.cmd_product_add)
        listp = pprod_sub.add_parser("list")
        listp.set_defaults(func=self.cmd_product_list)

        # --- Customer Subcommands ---
        pcust = sub.add_parser("customer", help="customer commands")
        pcust_sub = pcust.add_subparsers(dest="action")
        addc = pcust_sub.add_parser("add")
        addc.add_argument("--name", required=True)
        addc.add_argument("--email", required=True)
        addc.add_argument("--phone", required=True)
        addc.add_argument("--city")
        addc.set_defaults(func=self.cmd_customer_add)
        updatec = pcust_sub.add_parser("update")
        updatec.add_argument("--customer", type=int, required=True)
        updatec.add_argument("--phone")
        updatec.add_argument("--city")
        updatec.set_defaults(func=self.cmd_customer_update)
        delc = pcust_sub.add_parser("delete")
        delc.add_argument("--customer", type=int, required=True)
        delc.set_defaults(func=self.cmd_customer_delete)
        listc = pcust_sub.add_parser("list")
        listc.set_defaults(func=self.cmd_customer_list)
        searchc = pcust_sub.add_parser("search")
        searchc.add_argument("--email")
        searchc.add_argument("--city")
        searchc.set_defaults(func=self.cmd_customer_search)

        # --- Order Subcommands ---
        porder = sub.add_parser("order", help="order commands")
        porder_sub = porder.add_subparsers(dest="action")
        createo = porder_sub.add_parser("create")
        createo.add_argument("--customer", type=int, required=True)
        createo.add_argument("--item", required=True, nargs="+", help="prod_id:qty (repeatable)")
        createo.set_defaults(func=self.cmd_order_create)
        showo = porder_sub.add_parser("show")
        showo.add_argument("--order", type=int, required=True)
        showo.set_defaults(func=self.cmd_order_show)
        canco = porder_sub.add_parser("cancel")
        canco.add_argument("--order", type=int, required=True)
        canco.set_defaults(func=self.cmd_order_cancel)
        compo = porder_sub.add_parser("complete")
        compo.add_argument("--order", type=int, required=True)
        compo.set_defaults(func=self.cmd_order_complete)

        # --- Payment Subcommands ---
        ppay = sub.add_parser("payment", help="payment commands")
        ppay_sub = ppay.add_subparsers(dest="action")
        pay_process = ppay_sub.add_parser("process")
        pay_process.add_argument("--order", type=int, required=True)
        pay_process.add_argument("--method", type=str, choices=["Cash","Card","UPI"], required=True)
        pay_process.set_defaults(func=self.cmd_payment_process)
        pay_refund = ppay_sub.add_parser("refund")
        pay_refund.add_argument("--order", type=int, required=True)
        pay_refund.set_defaults(func=self.cmd_payment_refund)

        # --- Reporting Subcommands ---
        prep = sub.add_parser("report", help="reporting commands")
        prep_sub = prep.add_subparsers(dest="action")
        top_products = prep_sub.add_parser("top_products")
        top_products.set_defaults(func=self.cmd_report_top_products)
        revenue_last_month = prep_sub.add_parser("revenue_last_month")
        revenue_last_month.set_defaults(func=self.cmd_report_revenue_last_month)
        orders_per_customer = prep_sub.add_parser("orders_per_customer")
        orders_per_customer.set_defaults(func=self.cmd_report_orders_per_customer)
        frequent_cust = prep_sub.add_parser("frequent_customers")
        frequent_cust.add_argument("--min_orders", type=int, default=2)
        frequent_cust.set_defaults(func=self.cmd_report_frequent_customers)

        return parser

    def run(self):
        parser = self.build_parser()
        args = parser.parse_args()
        if not hasattr(args, "func"):
            parser.print_help()
            return
        args.func(args)


def main():
    cli = RetailCLI()
    cli.run()


if __name__ == "__main__":
    main()