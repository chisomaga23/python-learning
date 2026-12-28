contamination_percentage = int(input("Enter contamination percentage: %"))

if contamination_percentage <=0 or contamination_percentage >=100:
    print("invalid input")
elif   contamination_percentage < 5:
    print("Acceptable")

elif contamination_percentage <= 10:
    print("Warning")

else:
    print("Critical contamination")
    
