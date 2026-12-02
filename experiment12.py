# Experiment 12: Technical Content and Python Program Generation
# VS Code / Python version
from pathlib import Path
import pandas as pd

# Locate the CSV in the program folder or terminal folder.
filename = "experiment_12_technical_generation.csv"
program_dir = Path(__file__).resolve().parent
csv_path = program_dir / filename
if not csv_path.is_file():
    csv_path = Path.cwd() / filename
if not csv_path.is_file():
    raise SystemExit(
        f"CSV file not found. Place {filename} in:\n{program_dir}\n"
        f"or in the terminal folder:\n{Path.cwd()}"
    )

df = pd.read_csv(csv_path, dtype={"Task_ID": str}, keep_default_na=False)

templates = {
    "CSV Data Analysis": '''import pandas as pd

def column_average(filename, column):
    data = pd.read_csv(filename)
    if column not in data.columns:
        raise ValueError("Column not found")
    values = pd.to_numeric(data[column], errors="coerce").dropna()
    if values.empty:
        raise ValueError("No numeric values available")
    return round(values.mean(), 2)
''',
    "Temperature Conversion": '''def celsius_to_fahrenheit(celsius):
    if not isinstance(celsius, (int, float)):
        raise TypeError("Temperature must be numeric")
    return round((celsius * 9 / 5) + 32, 2)
''',
    "Password Validation": '''def check_password(password):
    checks = {
        "Minimum 8 characters": len(password) >= 8,
        "Uppercase": any(c.isupper() for c in password),
        "Lowercase": any(c.islower() for c in password),
        "Digit": any(c.isdigit() for c in password),
        "Special character": any(not c.isalnum() for c in password)
    }
    for rule, passed in checks.items():
        print(rule, ":", "Pass" if passed else "Fail")
    return all(checks.values())
''',
    "List Statistics": '''def list_statistics(values):
    if not values:
        raise ValueError("List cannot be empty")
    return {"minimum": min(values), "maximum": max(values),
            "range": max(values) - min(values)}
''',
    "Text Analysis": '''import string

def analyze_text(text):
    cleaned = text.translate(str.maketrans("", "", string.punctuation)).lower()
    words = cleaned.split()
    return {"total_words": len(words), "unique_words": len(set(words))}
'''
}

# Save the output folder next to this Python program.
output_dir = program_dir / "generated_technical_content"
output_dir.mkdir(exist_ok=True)

print("----- TECHNICAL CONTENT AND PYTHON PROGRAM GENERATION -----")
generated_files = set()
for _, row in df.iterrows():
    topic = row["Topic"]
    code = templates[topic]
    explanation = (
        f"Topic: {topic}\nAudience: {row['Audience']}\n"
        f"Task: {row['Task_Description']}\n"
        f"Requirements: {row['Requirements']}\n"
        "Approach: validate inputs, process data and present a clear result."
    )
    file_stem = row["Task_ID"].lower()
    code_path = output_dir / f"{file_stem}.py"
    notes_path = output_dir / f"{file_stem}_notes.txt"
    code_path.write_text(code, encoding="utf-8")
    notes_path.write_text(explanation, encoding="utf-8")
    generated_files.update((code_path, notes_path))
    print(f"\nTask ID: {row['Task_ID']} | Topic: {topic}")
    print(explanation)
    print("Saved:", code_path.name, "and", notes_path.name)

print("\nTotal generated files:", len(generated_files))
print("Output folder:", output_dir)
print("Template-based generation completed. No external LLM is called.")
