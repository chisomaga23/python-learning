sample_count = int(input("Enter number of sample: "))
cost_per_sample = float(input("Enter cost per sample: "))
total_cost = sample_count * cost_per_sample

print("Total sample: ", sample_count)
print("Cost per sample: ", cost_per_sample)
print("Total processing cost: ", total_cost)

print(type(sample_count))
print(type(cost_per_sample))
print(type(total_cost))