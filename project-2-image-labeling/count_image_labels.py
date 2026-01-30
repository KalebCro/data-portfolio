import csv

label_counts = {}

with open("labels.csv", "r", newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    
    if reader.fieldnames:
        reader.fieldnames = [fn.strip() for fn in reader.fieldnames]

    for row in reader:
        
        label = row.get("label")
        if label is None:
            for k in row.keys():
                if k and k.strip().lower() == "label":
                    label = row[k]
                    break
        if label is None:
           
            continue

        label = label.strip()

        if label in label_counts:
            label_counts[label] += 1
        else:
            label_counts[label] = 1

print("Image Label Summary:")
for label in sorted(label_counts):
    print(f"{label}: {label_counts[label]}")