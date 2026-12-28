sample_volume = int(input("enter sample volume: "))
correct_label = input("enter sample label: ").strip().lower() == "true"
contaminated = input("enter contamination: ").strip().lower() == "true"

if sample_volume >= 3 and correct_label ==True and contaminated == False:
    print("Accepted")

elif sample_volume < 3 and correct_label == True and contaminated == False:
    print("Rejected")

elif sample_volume >= 3 and correct_label == True and contaminated == True:
    print("Rejected")

elif sample_volume < 3 and correct_label == True and contaminated == True:
    print("Rejected")

elif sample_volume < 3 and correct_label == False and contaminated == False:
    print("Rejected")

else:
    print("Invalid input")


