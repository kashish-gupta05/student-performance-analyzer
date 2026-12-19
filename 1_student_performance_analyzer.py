"""
Project 1: Student Performance Analyzer
Skills: Python, Pandas, NumPy, Matplotlib

Ye program students ke marks ka data banata hai, analysis karta hai
(average, grade, topper, pass/fail) aur charts save karta hai.
"""

import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")  # chart ko file mein save karne ke liye
import matplotlib.pyplot as plt


def create_sample_data(n_students=30, seed=42):
    """Random student marks ka sample data banata hai."""
    rng = np.random.default_rng(seed)
    data = {
        "Roll_No": np.arange(1, n_students + 1),
        "Name": [f"Student_{i}" for i in range(1, n_students + 1)],
        "Maths": rng.integers(30, 100, n_students),
        "Physics": rng.integers(30, 100, n_students),
        "Chemistry": rng.integers(30, 100, n_students),
        "English": rng.integers(30, 100, n_students),
        "Computer": rng.integers(30, 100, n_students),
    }
    return pd.DataFrame(data)


def assign_grade(percentage):
    """Percentage ke hisaab se grade deta hai."""
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"


def analyze(df):
    """Total, percentage, grade aur result columns add karta hai."""
    subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = (df["Total"] / (len(subjects) * 100) * 100).round(2)
    df["Grade"] = df["Percentage"].apply(assign_grade)
    # Koi bhi subject 35 se kam ho toh fail
    df["Result"] = np.where((df[subjects] >= 35).all(axis=1), "Pass", "Fail")
    df["Rank"] = df["Total"].rank(ascending=False, method="min").astype(int)
    return df, subjects


def make_charts(df, subjects, out_prefix="student"):
    """3 charts banata hai aur PNG mein save karta hai."""
    # Chart 1: Subject-wise average
    plt.figure(figsize=(7, 4))
    averages = df[subjects].mean()
    averages.plot(kind="bar", color="steelblue")
    plt.title("Subject-wise Average Marks")
    plt.ylabel("Average Marks")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(f"{out_prefix}_subject_avg.png", dpi=120)
    plt.close()

    # Chart 2: Grade distribution
    plt.figure(figsize=(6, 4))
    grade_order = ["A+", "A", "B", "C", "D", "F"]
    df["Grade"].value_counts().reindex(grade_order, fill_value=0).plot(
        kind="bar", color="seagreen"
    )
    plt.title("Grade Distribution")
    plt.ylabel("Number of Students")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(f"{out_prefix}_grades.png", dpi=120)
    plt.close()

    # Chart 3: Percentage histogram
    plt.figure(figsize=(6, 4))
    plt.hist(df["Percentage"], bins=8, color="orange", edgecolor="black")
    plt.title("Percentage Distribution")
    plt.xlabel("Percentage")
    plt.ylabel("Students")
    plt.tight_layout()
    plt.savefig(f"{out_prefix}_percentage_hist.png", dpi=120)
    plt.close()


def main():
    df = create_sample_data()
    df, subjects = analyze(df)

    print("=== Top 5 Students ===")
    print(df.sort_values("Rank").head(5)[["Rank", "Name", "Total", "Percentage", "Grade"]])

    print("\n=== Subject-wise Average ===")
    print(df[subjects].mean().round(2))

    print("\n=== Pass / Fail Count ===")
    print(df["Result"].value_counts())

    print(f"\nClass Average Percentage: {df['Percentage'].mean():.2f}%")
    print(f"Highest Scorer: {df.loc[df['Total'].idxmax(), 'Name']}")

    df.to_csv("student_results.csv", index=False)
    make_charts(df, subjects)
    print("\nSaved: student_results.csv + 3 chart images")


if __name__ == "__main__":
    main()
