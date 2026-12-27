inventory = {
    1001: {'product': 'Laptop', 'quantity': 15, 'price': 999.99},
    1002: {'product': 'Wireless Mouse', 'quantity': 50, 'price': 19.99},
    1003: {'product': 'Monitor', 'quantity': 12, 'price': 249.99},
}

order_history = [
    {
        'order_id': 1,
        'products': [
            {'product_id': 1001, 'quantity': 1},
            {'product_id': 1002, 'quantity': 2},
        ],
        'discount_code': 'fCC2026',
        'status': 'queued',
    },
    {
        'order_id': 2,
        'products': [
            {'product_id': 1002, 'quantity': 1},
            {'product_id': 1003, 'quantity': 20},
        ],
        'discount_code': 'WELCOME5',
        'status': 'queued',
    },
    {
        'order_id': 3,
        'products': [
            {'product_id': 1003, 'quantity': 1},
            {'product_id': 1002, 'quantity': 1},
        ],
        'discount_code': 'SAVE15',
        'status': 'queued',
    },
    {
        'order_id': 4,
        'products': [
            {'product_id': 1001, 'quantity': 1},
            {'product_id': 9999, 'quantity': 1},
        ],
        'discount_code': None,
        'status': 'queued',
    },
    {
        'order_id': 5,
        'products': [
            {'product_id': 1002, 'quantity': 1},
            {'product_id': 1003, 'quantity': 1},
        ],
        'discount_code': 'fCC2026',
        'status': 'queued',
    },
]

discount_codes = {
    'fCC2026': 0.10,
    'WELCOME5': 0.05,
    'SAVE15': 0.15,
    'SUMMER20': 0.20,
}

def find_order(order_id, order_history):
    for order in order_history:
        if order["order_id"] == order_id:
            return order
    raise ValueError(f"Order ID {order_id} not found in order history.")


def verify_availability(order, inventory):
    for product in order["products"]:
        product_id = product["product_id"]

        if product_id not in inventory:
            raise ValueError(f"Product ID {product_id} is not in the inventory.")
        
        product_count = inventory[product_id]["quantity"]
        requested_for_order = product["quantity"]
        products_available = inventory[product_id]["quantity"]
        
        if product["quantity"] > inventory[product_id]["quantity"]:
            
            raise ValueError(f"Insufficient stock for product ID {product_id}: requested {requested_for_order}, available {products_available}.")

def get_discount_rate(order, discount_codes):
    if order["discount_code"] is None:
        return 0.0
    if order["discount_code"] not in discount_codes:
        raise ValueError(f"Invalid discount code: {order['discount_code']}.")
    return discount_codes[order["discount_code"]]

def process_order(order_id, order_history, inventory, discount_codes):
    try:
        order = find_order(order_id, order_history)
    except ValueError as e:
        print(f"Error processing order {order_id}: {e}")
        return

    try:
        availability = verify_availability(order, inventory)
        discount_rate = get_discount_rate(order, discount_codes)
    except ValueError as e:
        print(f"Error processing order {order_id}: {e}")
        order["status"] = "failed"
        print(f"Order {order_id} processing completed. Current status: failed")
        return
    
    total = 0
    for product in order["products"]:
        #print(inventory[product["product_id"]]["price"])
        total += inventory[product["product_id"]]["price"] * product["quantity"] * (1-discount_rate)
        inventory[product["product_id"]]["quantity"] -= product["quantity"]


    total = round(total, 2)
    print(f"Order {order_id} total: ${total:.2f}")
    order["status"] = "processed"
    if order["discount_code"] is not None:
        discount_codes.pop(order["discount_code"])
    print(f"Order {order_id} processing completed. Current status: processed")


process_order(1, order_history, inventory, discount_codes)
