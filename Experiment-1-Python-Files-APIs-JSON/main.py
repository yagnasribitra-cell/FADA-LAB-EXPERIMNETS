import csv
import json
from pathlib import Path

import requests

BASE_DIR = Path(__file__).parent
CSV_FILE = BASE_DIR / "student_records.csv"
OUTPUT_FILE = BASE_DIR / "student_results.json"
API_URL = "https://jsonplaceholder.typicode.com/users"


def calculate_grade(percentage):
    """Return a grade based on the student's percentage."""
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    return "F"


def read_student_records(file_path):
    """Read student records from a CSV file and return a list of dictionaries."""
    students = []

    with open(file_path, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            students.append({
                "student_id": int(row["student_id"]),
                "name": row["name"],
                "python": float(row["python"]),
                "mathematics": float(row["mathematics"]),
                "science": float(row["science"])
            })

    return students


def calculate_results(students):
    """Calculate total, percentage and grade for every student."""
    results = []

    for student in students:
        marks = [
            student["python"],
            student["mathematics"],
            student["science"]
        ]

        total = sum(marks)
        percentage = total / len(marks)

        result = {
            **student,
            "total": total,
            "percentage": round(percentage, 2),
            "grade": calculate_grade(percentage)
        }
        results.append(result)

    return results


def fetch_supplementary_data():
    """Fetch supplementary user details from a public REST API."""
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()

    api_users = response.json()
    supplementary_data = {}

    for user in api_users:
        supplementary_data[user["id"]] = {
            "email": user["email"],
            "city": user["address"]["city"],
            "phone": user["phone"]
        }

    return supplementary_data


def combine_student_and_api_data(results, supplementary_data):
    """Combine calculated student results with API information."""
    for student in results:
        student["supplementary_data"] = supplementary_data.get(
            student["student_id"],
            {"message": "No matching API record found"}
        )

    return results


def save_results(data, file_path):
    """Save the combined results into a JSON file."""
    with open(file_path, mode="w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def main():
    students = read_student_records(CSV_FILE)
    results = calculate_results(students)

    try:
        api_data = fetch_supplementary_data()
        print("Supplementary data fetched successfully from the REST API.")
    except requests.RequestException as error:
        print("Could not fetch API data:", error)
        print("Continuing with student results only.")
        api_data = {}

    combined_results = combine_student_and_api_data(results, api_data)
    save_results(combined_results, OUTPUT_FILE)

    print("\nSTUDENT RESULTS")
    print("-" * 65)

    for student in combined_results:
        print(
            f'{student["name"]:<15} '
            f'Total: {student["total"]:>6.1f}  '
            f'Percentage: {student["percentage"]:>6.2f}%  '
            f'Grade: {student["grade"]}'
        )

    print(f"\nCombined results saved to: {OUTPUT_FILE.name}")


if __name__ == "__main__":
    main()
