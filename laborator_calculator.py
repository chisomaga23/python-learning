total_samples = 250
positive_samples = 75
contaminated_samples = 15
laboratory_technician = 5
processing_cost_per_sample = 12.5

negative_samples = total_samples - positive_samples - contaminated_samples
positive_percentage = (positive_samples / total_samples) * 100
negative_percentage = (negative_samples / total_samples) * 100
contaminated_percentage = (contaminated_samples / total_samples) * 100
average_sample_bytech = total_samples / laboratory_technician
total_processing_cost = processing_cost_per_sample * total_samples
total_positive = positive_samples > negative_samples
sample_size = total_samples > 200

print("MICROBIOLOGY LABORATORY REPORT")

print("negative_samples:", negative_samples)
print("positive_percentage:", positive_percentage)
print("negative_percentage:", negative_percentage)

print("contaminated_percentage:", contaminated_percentage)
print("average_sample_bytech:", average_sample_bytech)

print("total_processing_cost:", total_processing_cost)
print("total_positive:", total_positive)
print("sample_size:", sample_size)

total_percentage = (positive_percentage + negative_percentage + contaminated_percentage)
print("total_percentage:", total_percentage)

print("valid_percentage:", total_percentage == 100)