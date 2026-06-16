# day2_python_data_files.py

import csv

input_file = "messy_employee_data_100_records.csv"
output_file = "cleaned_data.csv"

try:
    with open(input_file, "r", newline="", encoding="latin-1") as infile, \
         open(output_file, "w", newline="", encoding="utf-8") as outfile:

        reader = csv.reader(infile)
        writer = csv.writer(outfile)

        header = next(reader)
        header = [col.strip().lower() for col in header]
        writer.writerow(header)

        cleaned_count = 0
        skipped_count = 0

        for row in reader:

            if not row:
                skipped_count += 1
                continue

            cleaned_row = [value.strip().lower() for value in row]

            if any(value == "" for value in cleaned_row):
                skipped_count += 1
                continue

            writer.writerow(cleaned_row)
            cleaned_count += 1

    print("Data cleaning completed successfully!")
    print(f"Records cleaned: {cleaned_count}")
    print(f"Records skipped: {skipped_count}")
    print(f"Cleaned file saved as: {output_file}")

except FileNotFoundError:
    print(f"Error: '{input_file}' not found.")

except Exception as e:
    print("An error occurred:", e)

    # --------------------------------------------------
# 1. List Comprehension - Even Numbers
# --------------------------------------------------

def get_even_numbers(numbers):
    return [num for num in numbers if num % 2 == 0]

print("Even Numbers:", get_even_numbers([1, 2, 3, 4, 5, 6, 7, 8]))

# --------------------------------------------------
# 2. Dictionary Comprehension - Squares
# --------------------------------------------------

def number_squares(numbers):
    return {num: num ** 2 for num in numbers}

print("Squares:", number_squares([1, 2, 3, 4, 5]))

# --------------------------------------------------
# 3. Lambda Function - Sort Tuples
# --------------------------------------------------

data = [("apple", 5), ("banana", 2), ("orange", 8)]

sorted_data = sorted(data, key=lambda x: x[1])

print("Sorted Tuples:", sorted_data)

# --------------------------------------------------
# 4. map() - Convert Strings to Uppercase
# --------------------------------------------------

words = ["python", "data", "science"]

uppercase_words = list(map(str.upper, words))

print("Uppercase Words:", uppercase_words)

# --------------------------------------------------
# 5. filter() - Words Longer Than 4 Characters
# --------------------------------------------------

words = ["cat", "python", "book", "computer", "pen"]

long_words = list(filter(lambda word: len(word) > 4, words))

print("Long Words:", long_words)

# --------------------------------------------------
# 8. CSV Filter
# --------------------------------------------------

def filter_salary(csv_file, threshold):
    try:
        with open(csv_file, "r", encoding="utf-8") as file:

            reader = csv.reader(file)

            header = next(reader)

            print("\nEmployees with Salary >", threshold)

            for row in reader:
                try:
                    if float(row[3]) > threshold:
                        print(row)
                except:
                    pass

    except FileNotFoundError:
        print("CSV file not found.")

filter_salary("cleaned_data.csv", 50000)