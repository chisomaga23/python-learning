sample_volume = 5
correct_label = True

if sample_volume >=3 and correct_label == True:
    print("Sample accepted")
else:
    print("Sample rejected")


total_sample = 600
contamination_percentage = 8

if total_sample > 500 or contaminated_percentage > 10:
    print("Notify laboratory supervisor")

else:
    print("Routine monitoring")

sample_contaminated = False

if not sample_contaminated:
    print("Sample passed contamination check")

else:
    print("Sample failed contamination check")

print("NESTED CONDITIONAL STATEMENT")


correct_label = True
contaminated = False

if correct_label:
    if contaminated:
        print("Reject: Contaminated sample")
    else:
        print("Sample accepted")
else:
    print("Reject: incorrect labeling")