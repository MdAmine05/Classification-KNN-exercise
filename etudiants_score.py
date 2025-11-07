import numpy as np
import pandas as pd

np.random.seed(42)
N = 500

# variables 
note_math   = np.round(np.clip(np.random.normal(12, 4, N), 0, 20), 2)
note_info   = np.round(np.clip(np.random.normal(11, 5, N), 0, 20), 2)
note_projet = np.round(np.clip(np.random.normal(13, 3.5, N), 0, 20), 2)
assiduite   = np.round(np.clip(np.random.normal(85, 15, N), 0, 100), 2)
participation = np.round(np.clip(np.random.normal(60, 25, N), 0, 100), 2)


# score pour déterminer la classe
score = (0.3*note_math + 0.3*note_info + 0.2*note_projet) + 0.1*(assiduite/100) + 0.1*(participation/100)
score += np.random.normal(0, 1.5, N)

# mettre le score entre 0 et 20
score = np.clip(score, 0, 20)

# 14+ : Excellent, 8-14 : Moyen, <8 : En difficulté
labels = np.where(score >= 13, "Excellent",
         np.where(score >= 9, "Moyen", "En difficulté"))

df = pd.DataFrame({
    "note_math": note_math,
    "note_info": note_info,
    "note_projet": note_projet,
    "assiduite": assiduite,
    "participation": participation,
    "classe": labels
})

df.to_csv("etudiants.csv", index=False)
print("Dataset saved: etudiants.csv")
print(df['classe'].value_counts())

# Tableau récapitulatif
for classe in df["classe"].unique():
    print(f"\n📘 Statistiques pour la classe : {classe}\n")
    df_classe = df[df["classe"] == classe]
    stats = df_classe.describe().loc[["min", "max", "mean", "std"]].round(2)
    print(stats)
