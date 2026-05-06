def calculate_fine(days):
    fine = days * 0.50
    return fine

d = int(input("Days late: "))
amount = calculate_fine(d)
print("Fine: $", amount)