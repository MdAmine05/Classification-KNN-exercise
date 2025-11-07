import numpy as np
import pandas as pd

np.random.seed(42)

# nombre d'étudiants par classe
N1 = 350 # en difficulté
N2 = 400 # moyen
N3 = 250 # excellent

# generation des classe 

note_math_diff   = np.round(np.clip(np.random.normal(6, 2, N1), 0, 20), 2)
note_info_diff   = np.round(np.clip(np.random.normal(6, 2, N1), 0, 20), 2)
note_projet_diff = np.round(np.clip(np.random.normal(7, 2, N1), 0, 20), 2)
assiduite_diff   = np.round(np.clip(np.random.normal(50, 15, N1), 0, 100), 2)
participation_diff = np.round(np.clip(np.random.normal(20, 20, N1), 0, 100), 2)
classe_diff = ["En difficulté"] * N1


note_math_moy   = np.round(np.clip(np.random.normal(11, 2, N2), 0, 20), 2)
note_info_moy   = np.round(np.clip(np.random.normal(11, 2, N2), 0, 20), 2)
note_projet_moy = np.round(np.clip(np.random.normal(12, 2, N2), 0, 20), 2)
assiduite_moy   = np.round(np.clip(np.random.normal(70, 10, N2), 0, 100), 2)
participation_moy = np.round(np.clip(np.random.normal(60, 15, N2), 0, 100), 2)
classe_moy = ["Moyen"] * N2


note_math_exc   = np.round(np.clip(np.random.normal(16, 2, N3), 0, 20), 2)
note_info_exc   = np.round(np.clip(np.random.normal(16, 2, N3), 0, 20), 2)
note_projet_exc = np.round(np.clip(np.random.normal(17, 1.5, N3), 0, 20), 2)
assiduite_exc   = np.round(np.clip(np.random.normal(85, 10, N3), 0, 100), 2)
participation_exc = np.round(np.clip(np.random.normal(75, 10, N3), 0, 100), 2)
classe_exc = ["Excellent"] * N3

# groupement des données
df = pd.DataFrame({
    "note_math": np.concatenate([note_math_diff, note_math_moy, note_math_exc]),
    "note_info": np.concatenate([note_info_diff, note_info_moy, note_info_exc]),
    "note_projet": np.concatenate([note_projet_diff, note_projet_moy, note_projet_exc]),
    "assiduite": np.concatenate([assiduite_diff, assiduite_moy, assiduite_exc]),
    "participation": np.concatenate([participation_diff, participation_moy, participation_exc]),
    "classe": np.concatenate([classe_diff, classe_moy, classe_exc])
})

# melange des lignes
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# Sauvegarde
df.to_csv("etudiants.csv", index=False)
print("✅ Dataset équilibré sauvegardé : etudiants.csv")
print(df['classe'].value_counts())

# Tableau récapitulatif
for classe in df["classe"].unique():
    print(f"\n📘 Statistiques pour la classe : {classe}\n")
    df_classe = df[df["classe"] == classe]
    stats = df_classe.describe().loc[["min", "max", "mean", "std"]].round(2)
    print(stats)
