"""Product billing calculator."""

from src.utils import format_currency, read_float, read_int, read_non_empty_text

FREE_DELIVERY_THRESHOLD = 5000.0


def collect_product_details():
    return {
        "product_name": read_non_empty_text("Product name: "),
        "category": read_non_empty_text("Product category: "),
        "quantity": read_int("Quantity: ", minimum=0, allow_equal_min=False),
        "unit_price": read_float("Unit price: ", minimum=0),
        "discount_percentage": read_float("Discount percentage (0-100): ", minimum=0, maximum=100),
        "gst_percentage": read_float("GST percentage: ", minimum=0),
        "delivery_charge": read_float("Delivery charge: ", minimum=0),
    }


def calculate_bill(product):
    gross_amount = product["quantity"] * product["unit_price"]
    discount_amount = gross_amount * product["discount_percentage"] / 100
    amount_after_discount = gross_amount - discount_amount
    gst_amount = amount_after_discount * product["gst_percentage"] / 100
    payable_before_delivery = amount_after_discount + gst_amount
    delivery_applied = 0.0 if payable_before_delivery > FREE_DELIVERY_THRESHOLD else product["delivery_charge"]
    final_payable = payable_before_delivery + delivery_applied

    return {
        "gross_amount": gross_amount,
        "discount_amount": discount_amount,
        "amount_after_discount": amount_after_discount,
        "gst_amount": gst_amount,
        "payable_before_delivery": payable_before_delivery,
        "delivery_charge_applied": delivery_applied,
        "final_payable": final_payable,
        "delivery_waived": delivery_applied == 0 and product["delivery_charge"] > 0,
    }


def display_bill(product, bill):
    print("\nProduct Billing Summary")
    print(f"Product: {product['product_name']}")
    print(f"Category: {product['category']}")
    print(f"Quantity: {product['quantity']}")
    print(f"Unit price: {format_currency(product['unit_price'])}")
    print(f"Gross amount: {format_currency(bill['gross_amount'])}")
    print(f"Discount amount: {format_currency(bill['discount_amount'])}")
    print(f"Amount after discount: {format_currency(bill['amount_after_discount'])}")
    print(f"GST amount: {format_currency(bill['gst_amount'])}")
    if bill["delivery_waived"]:
        print(f"Delivery charge applied: {format_currency(0)} (waived)")
    else:
        print(f"Delivery charge applied: {format_currency(bill['delivery_charge_applied'])}")
    print(f"Final payable amount: {format_currency(bill['final_payable'])}")
