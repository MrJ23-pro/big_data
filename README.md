# Projet Big Data - US Accidents

Projet Spark réalisé en binôme par MrJ23-pro et son binôme dans le cadre du cours Big Data.

Analyse du dataset US Accidents (2016-2023, 7,7 millions d'enregistrements) avec Spark.

## Dataset

US Accidents (Sobhan Moosavi, Kaggle) : 2,8 Go de données CSV couvrant les accidents de la route aux États-Unis entre 2016 et 2023.

Lien : https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents

Le dataset contient 46 colonnes : informations temporelles (Start_Time, End_Time), coordonnées GPS (Start_Lat, Start_Lng), sévérité (1 à 4), données météo, État, ville, type de route, etc.

## Structure du projet

```
.
├── README.md
├── .gitignore
├── project (1).ipynb    # le notebook principal exécuté
├── project (1).html     # export HTML du notebook
└── data/                # ignoré par git, à télécharger soi-même
    ├── US_Accidents_March23.csv
    └── us_accidents.parquet/
```

## Installation

### 1. Cloner le repo

```bash
git clone https://github.com/MrJ23-pro/big_data.git
cd big_data
```

### 2. Java 17 requis pour Spark 4.1

Vérifier la version avec `java -version`. Si pas installé :
- macOS : `brew install openjdk@17`
- Linux : `sudo apt install openjdk-17-jdk`

### 3. Environnement Python

Python 3.10 ou plus récent.

```bash
python -m venv venv
source venv/bin/activate   # macOS / Linux
pip install pyspark==4.1.1 pyarrow jupyter pandas matplotlib seaborn plotly geopandas
```

### 4. Télécharger le dataset

Compte Kaggle requis. Générer un token API sur kaggle.com/settings/account, puis :

```bash
pip install kaggle
mkdir -p ~/.kaggle && mv ~/Downloads/kaggle.json ~/.kaggle/
chmod 600 ~/.kaggle/kaggle.json

mkdir -p data
kaggle datasets download -d sobhanmoosavi/us-accidents -p data --unzip
```

Le CSV `data/US_Accidents_March23.csv` doit faire environ 2,8 Go.

## Utilisation

### Lancer Jupyter

```bash
source venv/bin/activate
jupyter lab
```

Ouvrir `project (1).ipynb` et exécuter les cellules dans l'ordre. La section 1.5 écrit le Parquet partitionné par État dans `data/us_accidents.parquet/`, ce qui prend environ 15 minutes la première fois. Les sections suivantes utilisent ce Parquet et sont rapides.

### Lire directement le rendu

Le fichier `project (1).html` contient le notebook entièrement exécuté avec tous les graphiques. C'est suffisant pour consulter le rendu sans rien installer.

## Plan du notebook

1. Loading data as parquet files : ETL CSV vers Parquet partitionné par État
2. Exploring your data : filtrage géographique, détection d'outliers, analyse du plan d'exécution Spark, distribution croisée, démonstration RDD
3. Looking at time series : séries temporelles globales et filtrées
4. Geographic information : trois choroplèthes par État (counts, ratio, indicateur composite, slider temporel)
5. Conclusion

## Outils utilisés

- Spark 4.1.1 (PySpark) : tout le traitement de données
- Pandas : conversion finale pour la visualisation
- Matplotlib : bar charts et histogrammes
- Plotly Express : choroplèthes interactives avec slider
