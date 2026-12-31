import csv
import os
from collections import Counter

INPUT_FILE = "sample_data.csv"
OUTPUT_FILE = "cleaned_data.csv"
REPORT_FILE = "report.txt"

def clean_text(value):
    return " ".join(str(value).strip().split()).title()

def to_number(value):
    try:
        return float(str(value).strip())
    except:
        return None

def main():
    if not os.path.exists(INPUT_FILE):
        print("sample_data.csv not found")
        return

    with open(INPUT_FILE, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        fields = [f.strip().lower() for f in reader.fieldnames]

    total_before = len(rows)
    cleaned = []
    seen = set()
    duplicates = 0
    invalid = 0
    missing_fixed = 0

    for row in rows:
        data = {k.strip().lower(): (v or "") for k, v in row.items()}

        name = clean_text(data.get("name", ""))
        city = clean_text(data.get("city", ""))
        age = to_number(data.get("age", ""))
        marks = to_number(data.get("marks", ""))

        if not city:
            city = "Unknown"
            missing_fixed += 1

        if not name or age is None or marks is None:
            invalid += 1
            continue

        if age < 5 or age > 100 or marks < 0 or marks > 100:
            invalid += 1
            continue

        key = (name.lower(), int(age), marks, city.lower())
        if key in seen:
            duplicates += 1
            continue

        seen.add(key)
        cleaned.append({
            "name": name,
            "age": int(age),
            "marks": marks,
            "city": city
        })

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "age", "marks", "city"])
        writer.writeheader()
        writer.writerows(cleaned)

    marks_list = [r["marks"] for r in cleaned]
    average = sum(marks_list) / len(marks_list) if marks_list else 0
    topper = max(cleaned, key=lambda r: r["marks"]) if cleaned else None
    city_count = Counter(r["city"] for r in cleaned)

    report = f"""DATA CLEANING REPORT

Total rows before cleaning: {total_before}
Total rows after cleaning: {len(cleaned)}
Duplicate rows removed: {duplicates}
Invalid rows removed: {invalid}
Missing values fixed: {missing_fixed}

Average marks: {average:.2f}
Highest marks: {max(marks_list) if marks_list else 0}
Lowest marks: {min(marks_list) if marks_list else 0}
Topper: {topper['name'] if topper else 'None'}

Students by city:
"""
    for city, count in city_count.items():
        report += f"{city}: {count}\n"

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write(report)

    print(report)
    print("Cleaned data saved to cleaned_data.csv")
    print("Report saved to report.txt")

if __name__ == "__main__":
    main()
