def calculate_due(bill_amount, paid_amount):
    due = bill_amount - paid_amount
    return due

bill = 346
paid = 246

c = calculate_due(bill, paid)
print("Amount still due:", c)
