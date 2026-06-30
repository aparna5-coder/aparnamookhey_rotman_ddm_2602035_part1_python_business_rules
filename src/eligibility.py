"""Loan and campaign eligibility business rules."""

from src.customer import calculate_customer_summary, collect_customer_details
from src.utils import format_currency, format_percentage, read_float


def collect_loan_request():
    customer = collect_customer_details()
    requested_loan_amount = read_float("Requested loan amount: ", minimum=0, allow_equal_min=False)
    return customer, requested_loan_amount


def check_loan_eligibility(customer, requested_loan_amount):
    summary = calculate_customer_summary(customer)
    income = customer["monthly_income"]
    estimated_new_emi = requested_loan_amount * 0.02
    total_emi_ratio = ((customer["existing_emi"] + estimated_new_emi) / income * 100) if income > 0 else 100

    if customer["age"] < 21 or customer["age"] > 60:
        return "Rejected", "Age must be between 21 and 60 years for loan approval.", summary
    if income < 25000:
        return "Rejected", "Monthly income is below the minimum requirement of Rs. 25,000.", summary
    if customer["credit_score"] < 600:
        return "Rejected", "Credit score is below the acceptable limit of 600.", summary
    if summary["savings_percentage"] < 5:
        return "Rejected", "Savings percentage is too low to support a new loan.", summary
    if total_emi_ratio > 55:
        return "Rejected", "Total EMI-to-income ratio would exceed 55%.", summary

    if customer["credit_score"] >= 750 and summary["savings_percentage"] >= 20 and total_emi_ratio <= 40:
        return "Approved", "Credit score, savings, and EMI capacity meet approval rules.", summary

    return (
        "Manual Review Required",
        "Credit score is acceptable, but savings or EMI capacity needs manual verification.",
        summary,
    )


def display_loan_decision(customer, requested_loan_amount, decision, reason, summary):
    print("\nLoan Eligibility Decision")
    print(f"Customer: {customer['name']}")
    print(f"Requested loan amount: {format_currency(requested_loan_amount)}")
    print(f"Savings percentage: {format_percentage(summary['savings_percentage'])}")
    print(f"EMI-to-income ratio: {format_percentage(summary['emi_to_income_ratio'])}")
    print(f"Decision: {decision}")
    print(f"Reason: {reason}")


def assign_campaign(customer):
    summary = calculate_customer_summary(customer)
    city = customer["city"].strip().lower()

    if customer["segment"] in ("Premium", "Enterprise") and summary["customer_value_category"] == "High Value":
        campaign = "Premium Upsell Campaign"
        reason = "High-value Premium or Enterprise customer is suitable for premium upgrades."
    elif (
        summary["risk_category"] != "High Risk"
        and summary["savings_percentage"] >= 15
        and customer["credit_score"] >= 650
    ):
        campaign = "Loan Offer Campaign"
        reason = "Customer has acceptable credit quality and enough savings for a loan offer."
    elif customer["segment"] == "Standard" and city in ("delhi", "mumbai", "bengaluru", "bangalore", "chennai", "hyderabad", "pune"):
        campaign = "Cashback Campaign"
        reason = "Standard customer in a target city is eligible for cashback engagement."
    else:
        campaign = "No Campaign"
        reason = "Customer does not match the active campaign rules."

    return campaign, reason, summary


def display_campaign_decision(customer, campaign, reason, summary):
    print("\nCampaign Eligibility")
    print(f"Customer: {customer['name']}")
    print(f"Segment: {customer['segment']}")
    print(f"City: {customer['city']}")
    print(f"Savings percentage: {format_percentage(summary['savings_percentage'])}")
    print(f"Customer value category: {summary['customer_value_category']}")
    print(f"Campaign group: {campaign}")
    print(f"Reason: {reason}")
