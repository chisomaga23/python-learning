laboratory = input("Enter laboratory name: ")
total_sample = int(input("Enter total number of sample: "))
positive_sample = int(input("Enter number of positive sample: "))
contaminated_sample = int(input("Enter number of contaminated samples: "))
number_of_technician = int(input("Enter number of technicians: "))
cost_per_sample = float(input("Enter cost of operation per sample: "))

negative_sample = int(total_sample - positive_sample - contaminated_sample)
average_sample_per_technician = (total_sample / number_of_technician)
total_processing_cost = (cost_per_sample * total_sample)
positive_percentage = (positive_sample / total_sample) * 100
contaminated_percentage = (contaminated_sample / total_sample) * 100
negative_percentage = (negative_sample / total_sample) * 100
total_percentage = int(positive_percentage + negative_percentage + contaminated_percentage)
average_sample_per_technician = (total_sample / number_of_technician)

print("LABORATORY SAMPLE ANALYSIS REPORT")

print("negative sample: ", negative_sample)
print("positive sample: ", positive_sample)
print(f"total processing cost: {total_processing_cost:.2f}")
print(f"percentage of positive samples: {positive_percentage:.2f}%")
print(f"percentage of contaminated samples: {contaminated_percentage:.2f}%")
print(f"percentage of negative samples: {negative_percentage:.2f}%")
print(f"total percentage: {total_percentage:.2f}%")
print("valid_percentage: ", total_percentage == 100)
print(f"average sample per technician: {average_sample_per_technician:.2f}")
print("positive_exceeds_negatives: ", positive_sample > negative_sample)
print("total_exceeds_200: ", total_sample > 200)

print("laboratory name: ", laboratory)
print("total samples: ", total_sample)
print("contaminated samples: ", contaminated_sample)
print("number of technicians: ", number_of_technician)
