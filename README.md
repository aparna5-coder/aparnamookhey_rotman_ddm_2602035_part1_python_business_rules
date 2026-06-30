# Python Business Rules Engine

## Student Details

- **Student Name:** aparnamookhey
- **Student ID:** rotman_ddm_2602035
- **Repository Name:** aparnamookhey_rotman_ddm_2602035_part1_python_business_rules



## Project Summary

This project is a Python program for applying simple business rules. It runs in the terminal and gives a menu where the user can check customer details, calculate a product bill, decide loan eligibility, and choose a suitable marketing campaign.

The program is split into separate files so the logic is easier to read and test. The program also checks user input, so wrong values do not break the flow.

## Features

- Customer profile and financial summary
- Product billing calculator
- Loan eligibility decision
- Marketing campaign eligibility
- Input validation for numbers and text
- Separate Python files for each main part of the program

## Business Rules

### Customer Risk Category

Low Risk means the credit score is at least 750, savings percentage is at least 20 percent, and EMI-to-income ratio is not more than 30 percent.

Medium Risk means the credit score is at least 650, savings percentage is at least 10 percent, and EMI-to-income ratio is not more than 45 percent.

If the customer does not match these two cases, the customer is treated as High Risk.

### Customer Value Category

High Value is given to Enterprise customers, or to customers with income of at least Rs. 150,000 and savings of at least 25 percent.

Medium Value is given to Premium customers, or to customers with income of at least Rs. 60,000 and savings of at least 10 percent.

All other customers are marked as Low Value.

### Billing Rule

The free delivery limit is stored in `src/billing.py` as `FREE_DELIVERY_THRESHOLD = 5000.0`. If the final payable amount before delivery is more than Rs. 5,000, delivery charge is not added.

### Loan Eligibility

- Reject if age is below 21 or above 60
- Reject if monthly income is below Rs. 25,000
- Reject if credit score is below 600
- Reject if savings percentage is below 5 percent
- Reject if estimated total EMI-to-income ratio is above 55 percent
- Approve if credit score is at least 750, savings percentage is at least 20 percent, and estimated EMI-to-income ratio is at most 40 percent
- Send for manual review if the customer passes rejection checks but does not fully match approval rules

### Campaign Eligibility

- Premium Upsell Campaign for Premium or Enterprise customers with High Value category
- Loan Offer Campaign for customers who are not High Risk, have at least 15 percent savings, and have credit score of at least 650
- Cashback Campaign for Standard customers from Delhi, Mumbai, Bengaluru, Bangalore, Chennai, Hyderabad, or Pune
- No Campaign if no campaign rule matches

## File Structure

```text
studentname_studentid_part1_python_business_rules/
|
├── README.md
├── main.py
├── src/
│   ├── __init__.py
│   ├── customer.py
│   ├── billing.py
│   ├── eligibility.py
│   └── utils.py
├── outputs/
│   ├── sample_output.txt
│   └── screenshots/
└── tests/
    └── test_cases.md
```

`main.py` runs the menu. The `src` folder contains the main logic for customer details, billing, eligibility, and helper functions. The `outputs` folder has the sample output and screenshots. The `tests` folder contains the test cases used for checking the program.

## How to Run

Open the terminal inside this project folder and run:

```bash
python3 main.py
```

Then choose one option from the menu:

```text
1. Customer profile and financial summary
2. Product billing calculator
3. Loan eligibility decision
4. Campaign eligibility
5. Exit
```

## Sample Output

```text
Enter your choice (1-5): 1
Customer name: Asha Mehta
Age: 35
City: Mumbai
Monthly income: 120000
Monthly expenses: 45000
Existing EMI amount: 15000
Credit score (300-900): 780
Customer segment (Standard/Premium/Enterprise): Premium

Customer Profile Summary
Name: Asha Mehta
Monthly savings: Rs. 60,000.00
Savings percentage: 50.00%
EMI-to-income ratio: 12.50%
Risk category: Low Risk
Customer value category: Medium Value
```

A full run is also saved in `outputs/sample_output.txt`.

## Screenshots

Program screenshots are saved in `outputs/screenshots/`.

![Customer profile input](outputs/screenshots/Q1_1.png)
![Customer profile output](outputs/screenshots/Q1_2.png)
![Billing calculator](outputs/screenshots/Q1_3.png)
![Loan eligibility](outputs/screenshots/Q1_4.png)
![Campaign eligibility](outputs/screenshots/Q1_5.png)
![Exit screen](outputs/screenshots/Q1_6.png)

## Assumptions

- Monthly savings are income minus expenses minus existing EMI
- Savings percentage is calculated using monthly income
- EMI-to-income ratio is calculated using monthly income
- New loan EMI is estimated as 2 percent of the requested loan amount
- City matching for campaigns is not case sensitive
- Amounts are shown in Indian Rupees
