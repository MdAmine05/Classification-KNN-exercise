import numpy as np
import pandas as pd

# Génération du dataset
np.random.seed(42)
N = 1000
note_math   = np.round(np.clip(np.random.normal(12, 4, N), 0, 20), 2)
note_info   = np.round(np.clip(np.random.normal(11, 5, N), 0, 20), 2)
note_projet = np.round(np.clip(np.random.normal(13, 3.5, N), 0, 20), 2)
assiduite   = np.round(np.clip(np.random.normal(85, 15, N), 0, 100), 2)
participation = np.round(np.clip(np.random.normal(60, 25, N), 0, 100), 2)

# Calcul du score et création des labels
score = (note_math * 1.5 + note_info * 1.5 + note_projet * 1.0
         + assiduite * 0.1 + participation * 0.1)  # score sur 100
labels = np.where(score >= 75, "Excellent",
         np.where(score >= 50, "Moyen", "En difficulté"))

data = pd.DataFrame({
    "note_math": note_math,
    "note_info": note_info,
    "note_projet": note_projet,
    "assiduite": assiduite,
    "participation": participation,
    "classe": labels
})

data.to_csv("etudiants.csv", index=False)
print("Dataset saved: etudiants.csv")

print(data['classe'].value_counts())

# Tableau récapitulatif
for classe in data["classe"].unique():
    print(f"\n📘 Statistiques pour la classe : {classe}\n")
    df_classe = data[data["classe"] == classe]
    stats = df_classe.describe().loc[["min", "max", "mean", "std"]].round(2)
    print(stats)