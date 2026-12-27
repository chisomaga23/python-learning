total_sample = int(input("Enter total sample: "))

if total_sample >= 500:
    print("Critical Workload")

elif total_sample >= 300:
    print("High workload") 

elif total_sample >= 100:
    print("Moderate worload")

else:
    print("Low workload")