"""Input validation and output formatting helpers."""

ALLOWED_SEGMENTS = ("Standard", "Premium", "Enterprise")
CREDIT_SCORE_MIN = 300
CREDIT_SCORE_MAX = 900


def format_currency(amount):
    """Return a readable Indian Rupee amount."""
    return f"Rs. {amount:,.2f}"


def format_percentage(value):
    """Return a percentage with two decimal places."""
    return f"{value:.2f}%"


def read_non_empty_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Error: This value cannot be blank.")


def read_float(prompt, minimum=None, maximum=None, allow_equal_min=True, allow_equal_max=True):
    while True:
        try:
            value = float(input(prompt).strip())
        except ValueError:
            print("Error: Please enter a valid number.")
            continue

        if minimum is not None:
            if allow_equal_min and value < minimum:
                print(f"Error: Value must be at least {minimum}.")
                continue
            if not allow_equal_min and value <= minimum:
                print(f"Error: Value must be greater than {minimum}.")
                continue

        if maximum is not None:
            if allow_equal_max and value > maximum:
                print(f"Error: Value must be at most {maximum}.")
                continue
            if not allow_equal_max and value >= maximum:
                print(f"Error: Value must be less than {maximum}.")
                continue

        return value


def read_int(prompt, minimum=None, maximum=None, allow_equal_min=True, allow_equal_max=True):
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("Error: Please enter a whole number.")
            continue

        if minimum is not None:
            if allow_equal_min and value < minimum:
                print(f"Error: Value must be at least {minimum}.")
                continue
            if not allow_equal_min and value <= minimum:
                print(f"Error: Value must be greater than {minimum}.")
                continue

        if maximum is not None:
            if allow_equal_max and value > maximum:
                print(f"Error: Value must be at most {maximum}.")
                continue
            if not allow_equal_max and value >= maximum:
                print(f"Error: Value must be less than {maximum}.")
                continue

        return value


def read_segment(prompt):
    allowed_display = ", ".join(ALLOWED_SEGMENTS)
    while True:
        raw_value = input(prompt).strip()
        for segment in ALLOWED_SEGMENTS:
            if raw_value.lower() == segment.lower():
                return segment
        print(f"Error: Customer segment must be one of: {allowed_display}.")


def print_section(title):
    print()
    print(title)
