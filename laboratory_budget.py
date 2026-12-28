sample_unit = 100
unit_cost = 10
budget = float(input("enter budget: "))

total_processing_cost = sample_unit * unit_cost
difference = budget - total_processing_cost

print(f"Total processing cost: {total_processing_cost:.2f}")


if budget == total_processing_cost:
    print("exactly on budget")

elif total_processing_cost > budget:
    print("within budget")
    print(f"amount remaining: {difference:.2f}")

else:
    print("over budget")
    print(f"amount exceeding: {difference:.2f}")
