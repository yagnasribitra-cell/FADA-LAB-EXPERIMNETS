# Experiment 1: Python Essentials – Files, APIs & JSON

## Aim
Write a Python script that reads student records from a CSV file, calculates each student's total marks and grade using functions, lists and dictionaries, fetches supplementary information from a public REST API, and saves the combined result in a JSON file.

## Files
- `main.py` – reads the CSV, calculates totals/grades, calls the API, combines the data and writes JSON.
- `student_records.csv` – sample student marks.
- `requirements.txt` – required Python package.
- `student_results.json` – generated automatically after execution.

## Requirements
- Python 3
- Internet connection (for the REST API request)

## Steps to execute in VS Code (Windows PowerShell)

1. Open this folder in VS Code.
2. Open **Terminal → New Terminal**.
3. Install the required package:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Run the program:

   ```powershell
   python main.py
   ```

5. Check the terminal output and open `student_results.json` to see the combined result.

The program uses the JSONPlaceholder public API (`https://jsonplaceholder.typicode.com/users`). It matches API user IDs with the `student_id` values in the CSV. If the API is unavailable, the script still calculates and saves the student results without supplementary API details.

## Concepts used
- CSV file handling with the `csv` module
- Functions and return values
- Lists and dictionaries
- Loops and conditional statements
- REST API request using `requests`
- JSON parsing and writing using the `json` module
- Exception handling

## Expected result
The terminal displays each student's total, percentage and grade. A `student_results.json` file is created in the same folder with the calculated results and any matching API details.
