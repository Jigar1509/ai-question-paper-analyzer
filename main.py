
import os
import pandas as pd

from extract import extract_text
from question_extractor import extract_questions
from cleaner import clean_question
from analyzer import group_questions

# -----------------------------
# Load PDFs
# -----------------------------

pdf_files = [
    file
    for file in os.listdir("papers")
    if file.endswith(".pdf")
]

all_questions = []

for file in pdf_files:

    print(f"Processing: {file}")

    path = os.path.join(
        "papers",
        file
    )

    text = extract_text(path)

    questions = extract_questions(text)

    for q in questions:

        cleaned = clean_question(q)

        if cleaned:

            all_questions.append(
                {
                    "question": cleaned,
                    "source": file
                }
            )

print(
    f"\nTotal Questions Extracted: {len(all_questions)}"
)

# -----------------------------
# AI Grouping
# -----------------------------

groups = group_questions(
    all_questions
)

# Keep ALL groups
groups.sort(
    key=lambda g: len(g),
    reverse=True
)

# -----------------------------
# Output Files
# -----------------------------

csv_rows = []

with open(
    "frequent_questions.txt",
    "w",
    encoding="utf-8"
) as f:

    print("\n" + "=" * 80)
    print("QUESTION ANALYSIS REPORT")
    print("=" * 80)

    for rank, group in enumerate(
        groups,
        start=1
    ):

        representative = min(
            [q["question"] for q in group],
            key=len
        )

        sources = sorted(
            set(
                q["source"]
                for q in group
            )
        )

        frequency = len(group)

        # Importance Level

        if frequency >= 3:
            level = "Very High"

        elif frequency == 2:
            level = "High"

        else:
            level = "Low"

        # Console

        print("\n" + "=" * 80)

        print(f"Rank #{rank}")
        print(f"Frequency : {frequency}")
        print(f"Importance : {level}")

        print("\nRepresentative Question:")
        print(representative)

        print("\nAppeared In:")

        for source in sources:
            print(f" • {source}")

        # TXT

        f.write("=" * 80 + "\n")

        f.write(f"Rank #{rank}\n")
        f.write(f"Frequency : {frequency}\n")
        f.write(f"Importance : {level}\n\n")

        f.write(
            f"Representative Question:\n"
        )

        f.write(
            representative + "\n\n"
        )

        f.write(
            "Appeared In:\n"
        )

        for source in sources:

            f.write(
                f" • {source}\n"
            )

        f.write("\n")

        # CSV

        csv_rows.append(
            {
                "Rank": rank,
                "Frequency": frequency,
                "Importance": level,
                "Representative Question": representative,
                "Papers": ", ".join(sources)
            }
        )

# -----------------------------
# Save CSV
# -----------------------------

df = pd.DataFrame(csv_rows)

df.sort_values(
    by="Frequency",
    ascending=False,
    inplace=True
)

df.to_csv(
    "question_analysis.csv",
    index=False
)

print(
    "\nResults saved to:"
)

print(
    " • frequent_questions.txt"
)

print(
    " • question_analysis.csv"
)
