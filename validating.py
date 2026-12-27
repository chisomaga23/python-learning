total_sample = int(input("Enter total sample: "))
positive_sample = int(input("Enter positive sample: "))

if total_sample <= 0:
    print("Error: Total sample must be greater than zero")

elif positive_sample < 0:
    print("Error: positive samples cannot be negative")

elif positive_sample > total_sample:
    print("Error: positive samples exceeds total sample")

else:
    negative_sample = total_sample - positive_sample
    print("negatve sample: ", negative_sample)


technician = int(input("enter number of technician"))

if technician <= 0:
    print("Error: Invalid number of technicians")

else:
    average = total_sample / technician
    print(f"Average workload: {average:.2f}")