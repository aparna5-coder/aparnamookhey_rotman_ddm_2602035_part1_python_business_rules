"""Customer profile calculations and business rules."""

from src.utils import (
    CREDIT_SCORE_MAX,
    CREDIT_SCORE_MIN,
    format_currency,
    format_percentage,
    read_float,
    read_int,
    read_non_empty_text,
    read_segment,
)


def collect_customer_details():
    return {
        "name": read_non_empty_text("Customer name: "),
        "age": read_int("Age: ", minimum=0),
        "city": read_non_empty_text("City: "),
        "monthly_income": read_float("Monthly income: ", minimum=0),
        "monthly_expenses": read_float("Monthly expenses: ", minimum=0),
        "existing_emi": read_float("Existing EMI amount: ", minimum=0),
        "credit_score": read_int(
            "Credit score (300-900): ",
            minimum=CREDIT_SCORE_MIN,
            maximum=CREDIT_SCORE_MAX,
        ),
        "segment": read_segment("Customer segment (Standard/Premium/Enterprise): "),
    }


def calculate_customer_summary(customer):
    income = customer["monthly_income"]
    savings = income - customer["monthly_expenses"] - customer["existing_emi"]
    savings_percentage = (savings / income * 100) if income > 0 else 0
    emi_to_income_ratio = (customer["existing_emi"] / income * 100) if income > 0 else 100
    risk_category = get_risk_category(customer["credit_score"], savings_percentage, emi_to_income_ratio)
    value_category = get_customer_value_category(income, savings_percentage, customer["segment"])

    return {
        "monthly_savings": savings,
        "savings_percentage": savings_percentage,
        "emi_to_income_ratio": emi_to_income_ratio,
        "risk_category": risk_category,
        "customer_value_category": value_category,
    }


def get_risk_category(credit_score, savings_percentage, emi_to_income_ratio):
    if credit_score >= 750 and savings_percentage >= 20 and emi_to_income_ratio <= 30:
        return "Low Risk"
    if credit_score >= 650 and savings_percentage >= 10 and emi_to_income_ratio <= 45:
        return "Medium Risk"
    return "High Risk"


def get_customer_value_category(monthly_income, savings_percentage, segment):
    if segment == "Enterprise" or (monthly_income >= 150000 and savings_percentage >= 25):
        return "High Value"
    if segment == "Premium" or (monthly_income >= 60000 and savings_percentage >= 10):
        return "Medium Value"
    return "Low Value"


def display_customer_summary(customer, summary):
    print("\nCustomer Profile Summary")
    print(f"Name: {customer['name']}")
    print(f"Age: {customer['age']}")
    print(f"City: {customer['city']}")
    print(f"Segment: {customer['segment']}")
    print(f"Monthly income: {format_currency(customer['monthly_income'])}")
    print(f"Monthly expenses: {format_currency(customer['monthly_expenses'])}")
    print(f"Existing EMI: {format_currency(customer['existing_emi'])}")
    print(f"Credit score: {customer['credit_score']}")
    print(f"Monthly savings: {format_currency(summary['monthly_savings'])}")
    print(f"Savings percentage: {format_percentage(summary['savings_percentage'])}")
    print(f"EMI-to-income ratio: {format_percentage(summary['emi_to_income_ratio'])}")
    print(f"Risk category: {summary['risk_category']}")
    print(f"Customer value category: {summary['customer_value_category']}")
