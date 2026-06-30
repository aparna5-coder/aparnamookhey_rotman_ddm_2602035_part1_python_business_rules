# Test Cases

## Test Case 1: Low-risk customer summary normal case

- Input values: Name Asha, age 35, city Mumbai, income 120000, expenses 45000, EMI 15000, credit score 780, segment Premium
- Expected output or decision: Monthly savings Rs. 60,000.00, savings 50.00%, EMI ratio 12.50%, Low Risk, Medium Value
- Reason: Credit score is above 750, savings are above 20%, and EMI ratio is below 30%. Premium segment gives at least Medium Value.

## Test Case 2: High-risk customer summary

- Input values: Name Dev, age 29, city Jaipur, income 40000, expenses 30000, EMI 12000, credit score 590, segment Standard
- Expected output or decision: Monthly savings Rs. -2,000.00, savings -5.00%, EMI ratio 30.00%, High Risk, Low Value
- Reason: Credit score is below 650 and savings percentage is negative.

## Test Case 3: Medium-risk customer boundary case

- Input values: Name Nisha, age 31, city Chennai, income 70000, expenses 36000, EMI 14000, credit score 650, segment Standard
- Expected output or decision: Monthly savings Rs. 20,000.00, savings 28.57%, EMI ratio 20.00%, Medium Risk, Medium Value
- Reason: Credit score is exactly at the Medium Risk minimum and the customer has enough savings and low EMI ratio.

## Test Case 4: High-value enterprise customer

- Input values: Name Meera, age 39, city Bengaluru, income 180000, expenses 65000, EMI 25000, credit score 820, segment Enterprise
- Expected output or decision: Monthly savings Rs. 90,000.00, savings 50.00%, Low Risk, High Value
- Reason: Enterprise segment qualifies the customer as High Value and the financial indicators qualify as Low Risk.

## Test Case 5: Billing with delivery charge waived

- Input values: Product Laptop, category Electronics, quantity 2, unit price 55000, discount 10%, GST 18%, delivery charge 500
- Expected output or decision: Gross Rs. 110,000.00, discount Rs. 11,000.00, GST Rs. 17,820.00, delivery Rs. 0.00, final payable Rs. 116,820.00
- Reason: Payable before delivery is above the Rs. 5,000 free-delivery threshold.

## Test Case 6: Billing with delivery charge applied

- Input values: Product Notebook, category Stationery, quantity 5, unit price 100, discount 0%, GST 5%, delivery charge 80
- Expected output or decision: Gross Rs. 500.00, GST Rs. 25.00, delivery Rs. 80.00, final payable Rs. 605.00
- Reason: Payable before delivery is Rs. 525.00, which is not above the free-delivery threshold.

## Test Case 7: Billing threshold boundary

- Input values: Product Desk, category Furniture, quantity 1, unit price 5000, discount 0%, GST 0%, delivery charge 300
- Expected output or decision: Delivery charge Rs. 300.00, final payable Rs. 5,300.00
- Reason: Delivery is waived only when payable before delivery is above Rs. 5,000, not equal to Rs. 5,000.

## Test Case 8: Billing with full discount

- Input values: Product Promo Mug, category Gifts, quantity 3, unit price 200, discount 100%, GST 18%, delivery charge 50
- Expected output or decision: Gross Rs. 600.00, discount Rs. 600.00, amount after discount Rs. 0.00, GST Rs. 0.00, final payable Rs. 50.00
- Reason: A 100% discount reduces taxable value to zero, but delivery still applies because the threshold is not crossed.

## Test Case 9: Approved loan

- Input values: Age 32, income 150000, expenses 50000, EMI 10000, credit score 810, segment Premium, requested loan Rs. 500,000
- Expected output or decision: Approved
- Reason: Customer is in the valid age range, has high income, credit score above 750, savings above 20%, and total estimated EMI ratio below 40%.

## Test Case 10: Rejected loan due to credit score

- Input values: Age 40, income 80000, expenses 30000, EMI 10000, credit score 550, segment Standard, requested loan Rs. 300,000
- Expected output or decision: Rejected
- Reason: Credit score is below the minimum acceptable value of 600 for loan eligibility.

## Test Case 11: Rejected loan due to age boundary

- Input values: Age 61, income 100000, expenses 30000, EMI 10000, credit score 780, segment Premium, requested loan Rs. 200,000
- Expected output or decision: Rejected
- Reason: Loan approval age must be between 21 and 60 years.

## Test Case 12: Manual review loan

- Input values: Age 42, income 90000, expenses 35000, EMI 18000, credit score 710, segment Standard, requested loan Rs. 600,000
- Expected output or decision: Manual Review Required
- Reason: Credit score is acceptable but does not meet the automatic approval score rule.

## Test Case 13: Premium upsell campaign

- Input values: Age 39, city Bengaluru, income 180000, expenses 65000, EMI 25000, credit score 820, segment Enterprise
- Expected output or decision: Premium Upsell Campaign
- Reason: Enterprise customer is classified as High Value.

## Test Case 14: Loan offer campaign

- Input values: Age 34, city Pune, income 90000, expenses 35000, EMI 10000, credit score 720, segment Standard
- Expected output or decision: Loan Offer Campaign
- Reason: Customer is not High Risk, has savings above 15%, and credit score is at least 650.

## Test Case 15: Cashback campaign

- Input values: Age 26, city Delhi, income 45000, expenses 28000, EMI 5000, credit score 640, segment Standard
- Expected output or decision: Cashback Campaign
- Reason: Standard customer is in a target campaign city and does not qualify for higher-priority campaigns.

## Test Case 16: No campaign

- Input values: Age 30, city Kochi, income 30000, expenses 25000, EMI 3000, credit score 610, segment Standard
- Expected output or decision: No Campaign
- Reason: Customer does not meet Premium Upsell, Loan Offer, or Cashback campaign rules.

## Test Case 17: Invalid age input

- Input values: Age -5
- Expected output or decision: Error message and prompt asks for age again
- Reason: Age cannot be negative.

## Test Case 18: Invalid credit score input

- Input values: Credit score 950
- Expected output or decision: Error message and prompt asks for credit score again
- Reason: Credit score must be within the valid range of 300 to 900.

## Test Case 19: Invalid product quantity input

- Input values: Quantity 0
- Expected output or decision: Error message and prompt asks for quantity again
- Reason: Product quantity must be greater than 0.

## Test Case 20: Invalid segment input

- Input values: Segment Gold
- Expected output or decision: Error message and prompt asks for segment again
- Reason: Segment must be Standard, Premium, or Enterprise.

## Test Case 21: Invalid discount input

- Input values: Discount percentage 120
- Expected output or decision: Error message and prompt asks for discount again
- Reason: Discount percentage must be between 0 and 100.

## Test Case 22: Invalid GST input

- Input values: GST percentage -18
- Expected output or decision: Error message and prompt asks for GST again
- Reason: GST percentage cannot be negative.
