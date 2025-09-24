# steps/ingest.py
import pandas as pd
import os

# Set paths to raw data
RAW_DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'raw')
STUDENTS_CSV = os.path.join(RAW_DATA_DIR, 'students_dataset.csv')
INTERNSHIPS_CSV = os.path.join(RAW_DATA_DIR, 'internships_dataset.csv')

def load_students():
    """Load students dataset and return pandas DataFrame."""
    try:
        df = pd.read_csv(STUDENTS_CSV)
        print("=== Students Dataset Info ===")
        print(df.info())
        print("\nMissing values per column:")
        print(df.isnull().sum())
        print("\nSample rows:")
        print(df.head())
        return df
    except FileNotFoundError:
        print(f"File not found: {STUDENTS_CSV}")
        return None

def load_internships():
    """Load internships dataset and return pandas DataFrame."""
    try:
        df = pd.read_csv(INTERNSHIPS_CSV)
        print("=== Internships Dataset Info ===")
        print(df.info())
        print("\nMissing values per column:")
        print(df.isnull().sum())
        print("\nSample rows:")
        print(df.head())
        return df
    except FileNotFoundError:
        print(f"File not found: {INTERNSHIPS_CSV}")
        return None

if __name__ == "__main__":
    students_df = load_students()
    internships_df = load_internships()
