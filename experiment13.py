# Experiment 13: Personalized Study Assistant
# VS Code / Python version
from pathlib import Path
import pandas as pd
import re

# Locate the CSV in the program folder or terminal folder.
filename = "experiment_13_study_materials.csv"
program_folder = Path(__file__).resolve().parent
csv_path = program_folder / filename
if not csv_path.is_file():
    csv_path = Path.cwd() / filename
if not csv_path.is_file():
    raise SystemExit(
        f"CSV file not found. Place {filename} in:\n"
        f"{program_folder}\n"
        f"or in the terminal folder:\n{Path.cwd()}"
    )

df = pd.read_csv(csv_path, keep_default_na=False)


def tokenize(text):
    return set(re.findall(r"[a-zA-Z]+", str(text).lower()))


def retrieve_material(query):
    query_words = tokenize(query)
    scores = []

    for _, row in df.iterrows():
        searchable_text = " ".join([
            str(row["Topic"]), str(row["Concept"]),
            str(row["Explanation"]), str(row["Keywords"])
        ])
        material_words = tokenize(searchable_text)
        score = len(query_words & material_words) / max(len(query_words), 1)
        scores.append(score)

    if not scores or max(scores) == 0:
        return None, 0

    best_index = scores.index(max(scores))
    return df.iloc[best_index], scores[best_index]


def study_assistant(query):
    material, score = retrieve_material(query)
    if material is None:
        print("No matching material found. Try another concept.")
        return

    print("\n----- PERSONALIZED STUDY NOTES -----")
    print("Topic :", material["Topic"])
    print("Concept :", material["Concept"])
    print("Explanation :", material["Explanation"])
    print("Match score :", round(score * 100, 2), "%")

    print("\n----- QUICK QUIZ -----")
    print("Question :", material["Quiz_Question"])
    print("Difficulty :", material["Difficulty"])
    print("Answer :", material["Answer"])


if __name__ == "__main__":
    print("Available concepts:", ", ".join(df["Concept"].tolist()))
    query = input("\nEnter a topic or concept to study: ")
    study_assistant(query)
    print("\nStudy assistant session completed.")
    print("Note: Matching is based on CSV keyword overlap, not a live Generative AI model.")
