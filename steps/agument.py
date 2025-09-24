import pandas as pd
import numpy as np
import os
import random
from faker import Faker
fake = Faker()

# Set paths
RAW_DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'raw')
PROCESSED_DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'processed')
os.makedirs(PROCESSED_DATA_DIR, exist_ok=True)

STUDENTS_CSV = os.path.join(RAW_DATA_DIR, 'students.csv')
INTERNSHIPS_CSV = os.path.join(RAW_DATA_DIR, 'internships.csv')

def introduce_noise_students(df):
    df = df.copy()
    n = len(df)

    # Random missing values in Skills, Qualification, Location_Preferences, Sector_Interests
    for col in ['Skills', 'Qualification', 'Location_Preferences', 'Sector_Interests']:
        idx = np.random.choice(n, size=int(0.05*n), replace=False)
        df.loc[idx, col] = np.nan

    # Random typos in Name
    idx = np.random.choice(n, size=int(0.05*n), replace=False)
    for i in idx:
        df.at[i, 'Name'] = df.at[i, 'Name'] + random.choice([' ', '1', '!', '?'])

    # Random extra skills
    extra_skills = ['Basket Weaving', 'Quantum Mechanics', 'Origami', 'Rocket Science']
    for i in range(n):
        if isinstance(df.at[i, 'Skills'], str) and random.random() < 0.2:
            current_skills = eval(df.at[i, 'Skills'])
            current_skills.append(random.choice(extra_skills))
            df.at[i, 'Skills'] = str(current_skills)

    # Outliers in Experience
    idx = np.random.choice(n, size=int(0.02*n), replace=False)
    df.loc[idx, 'Experience'] = df.loc[idx, 'Experience'] * random.randint(2, 5)

    # Duplicates
    duplicates = df.sample(frac=0.01)
    df = pd.concat([df, duplicates], ignore_index=True)

    return df

def introduce_noise_internships(df):
    df = df.copy()
    n = len(df)

    # Random missing values in Sector, Cities, Skills_Required, Qualification_Required
    for col in ['Sector', 'Cities', 'Skills_Required', 'Qualification_Required']:
        idx = np.random.choice(n, size=int(0.05*n), replace=False)
        df.loc[idx, col] = np.nan

    # Random typos in Job_Title
    idx = np.random.choice(n, size=int(0.05*n), replace=False)
    for i in idx:
        df.at[i, 'Job_Title'] = df.at[i, 'Job_Title'] + random.choice(['!', ' ', '2'])

    # Extra skills
    extra_skills = ['Origami', 'Quantum Mechanics', 'Rocket Science', 'Basket Weaving']
    for i in range(n):
        if isinstance(df.at[i, 'Skills_Required'], str) and random.random() < 0.2:
            current_skills = eval(df.at[i, 'Skills_Required'])
            current_skills.append(random.choice(extra_skills))
            df.at[i, 'Skills_Required'] = str(current_skills)

    # Outliers in Stipend and Capacity
    idx = np.random.choice(n, size=int(0.02*n), replace=False)
    df.loc[idx, 'Stipend'] = df.loc[idx, 'Stipend'] * random.randint(2, 5)
    df.loc[idx, 'Number_of_Openings'] = df.loc[idx, 'Number_of_Openings'] * random.randint(2, 5)

    # Duplicates
    duplicates = df.sample(frac=0.01)
    df = pd.concat([df, duplicates], ignore_index=True)

    return df

def main():
    # Load datasets
    students_df = pd.read_csv(STUDENTS_CSV)
    internships_df = pd.read_csv(INTERNSHIPS_CSV)

    # Introduce noise
    students_augmented = introduce_noise_students(students_df)
    internships_augmented = introduce_noise_internships(internships_df)

    # Save augmented datasets
    students_augmented.to_csv(os.path.join(PROCESSED_DATA_DIR, 'students_augmented.csv'), index=False)
    internships_augmented.to_csv(os.path.join(PROCESSED_DATA_DIR, 'internships_augmented.csv'), index=False)

    # Print sample rows
    print("=== Sample Augmented Students ===")
    print(students_augmented.head())
    print("\n=== Sample Augmented Internships ===")
    print(internships_augmented.head())

if __name__ == "__main__":
    main()
