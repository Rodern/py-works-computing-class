total = 0
for i in range(1, 21):
    price = int(input(f"Enter cost for Item {i}: "))
    total += price

print(f"The total cost is: {total} XAF")
print(f"The average cost is: {total/20} XAF")
    