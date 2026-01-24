import csv 

label_counts = {}

with open("data.csv", "r") as file: 
    reader = csv.DictReader(file)

        else: 
            label_counts[label] = 1 

print("Label Summary:")
for label in label_counts:
    print(f"{label}: {label_counts[label]}")
