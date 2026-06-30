"""Menu-driven command-line business rules engine."""

from src.billing import calculate_bill, collect_product_details, display_bill
from src.customer import calculate_customer_summary, collect_customer_details, display_customer_summary
from src.eligibility import (
    assign_campaign,
    check_loan_eligibility,
    collect_loan_request,
    display_campaign_decision,
    display_loan_decision,
)
from src.utils import print_section


def show_menu():
    print_section("Python Business Rules Engine")
    print("1. Customer profile and financial summary")
    print("2. Product billing calculator")
    print("3. Loan eligibility decision")
    print("4. Campaign eligibility")
    print("5. Exit")


def handle_customer_summary():
    customer = collect_customer_details()
    summary = calculate_customer_summary(customer)
    display_customer_summary(customer, summary)


def handle_billing():
    product = collect_product_details()
    bill = calculate_bill(product)
    display_bill(product, bill)


def handle_loan_eligibility():
    customer, requested_loan_amount = collect_loan_request()
    decision, reason, summary = check_loan_eligibility(customer, requested_loan_amount)
    display_loan_decision(customer, requested_loan_amount, decision, reason, summary)


def handle_campaign_eligibility():
    customer = collect_customer_details()
    campaign, reason, summary = assign_campaign(customer)
    display_campaign_decision(customer, campaign, reason, summary)


def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            handle_customer_summary()
        elif choice == "2":
            handle_billing()
        elif choice == "3":
            handle_loan_eligibility()
        elif choice == "4":
            handle_campaign_eligibility()
        elif choice == "5":
            print("Thank you for using the Business Rules Engine.")
            break
        else:
            print("Error: Please enter a valid menu option from 1 to 5.")


if __name__ == "__main__":
    main()
