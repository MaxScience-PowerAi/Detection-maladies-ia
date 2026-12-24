import pandas as pd
import openpyxl

#prise en main du fichier
df = pd.read_csv('dataset_mission_jour2.csv')
#print(df)

#reconnaissance
print(df.head())
print("\n")
print(df.tail())
print("\n")
print(df.shape)
print("\n")
print(df.columns)
print("\n")
print(df.dtypes)
print("\n")
print(df.info())
print("\n")
print("\n")

print("\tMission 1 : Reconnaissance du dataset\n")
print("L'age moyen est de : ", df.Age.mean())
print("\n")
print("L'age maximum indiquer est de : ", df.Age.max())
print("\n")
print("la glycemie moyenne est de : ", df.Glucose.mean())
print("\n")
print("L' IMC moyen est de : ", df.BMI.mean())

print("\n")
print("\n")

print("\tMission 3 : Audit de qualité des données\n")

print("\tMission 3A : Valeurs manquantes\n")

print(df.isnull().sum())
print("\n")
manquante = df[(df.Glucose.isnull()) | (df.BMI.isnull()) | (df.BloodPressure.isnull())]
print(manquante)
print("\n")

print("\tMission 3B : Doublons\n")
print("Le nombre de lignes dupliquées est de : ",df.duplicated().sum())
print("\n")
print(df[df.duplicated()])

print("\n")
print("\tMission 3D : Les valeurs suspectes\n")

suspects = df.loc[(df.Age > 122) | (df.Age <1) | ((df.Sex != 'F') & (df.Sex != 'M')) | (((df.Glucose < 70) | (df.Glucose > 126)) & ((df.BloodPressure>150) | (df.BloodPressure<18.5)) & ((df.BMI<18.5) | (df.BMI>29.9)))]
print(suspects)






