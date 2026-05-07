class Order:
    def __init__(self, order_id, customer_name, order_date):
        self.order_id = order_id
        self.customer_name = customer_name
        self.order_date = order_date
        self.status = "Pending"

    def update_status(self, status):
        self.status = status

    def get_status(self):
        return self.status

class OrderTrackingSystem:
    def __init__(self):
        self.orders = {}

    def add_order(self, order):
        self.orders[order.order_id] = order

    def get_order(self, order_id):
        return self.orders.get(order_id)

    def update_order_status(self, order_id, status):
        order = self.get_order(order_id)
        if order:
            order.update_status(status)

    def get_all_orders(self):
        return list(self.orders.values())

class Customer:
    def __init__(self, customer_id, customer_name):
        self.customer_id = customer_id
        self.customer_name = customer_name

    def place_order(self, order_id, order_date):
        order = Order(order_id, self.customer_name, order_date)
        return order

class EcommerceSystem:
    def __init__(self):
        self.order_tracking_system = OrderTrackingSystem()
        self.customers = {}

    def add_customer(self, customer):
        self.customers[customer.customer_id] = customer

    def get_customer(self, customer_id):
        return self.customers.get(customer_id)

    def place_order(self, customer_id, order_id, order_date):
        customer = self.get_customer(customer_id)
        if customer:
            order = customer.place_order(order_id, order_date)
            self.order_tracking_system.add_order(order)

    def update_order_status(self, order_id, status):
        self.order_tracking_system.update_order_status(order_id, status)

    def get_all_orders(self):
        return self.order_tracking_system.get_all_orders()

ecommerce_system = EcommerceSystem()

customer1 = Customer(1, "John Doe")
ecommerce_system.add_customer(customer1)

ecommerce_system.place_order(1, 1, "2022-01-01")

order = ecommerce_system.order_tracking_system.get_order(1)
print(order.customer_name)
print(order.order_date)
print(order.get_status())

ecommerce_system.update_order_status(1, "Shipped")
print(order.get_status())

all_orders = ecommerce_system.get_all_orders()
for order in all_orders:
    print(order.customer_name)
    print(order.order_date)
    print(order.get_status())