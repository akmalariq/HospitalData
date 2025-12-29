# 🏥 Hospital Data Analysis

A data engineering project that loads and analyzes US hospital charges data (2011-2015) using Python and SQLite.

## 📊 Dataset

Medicare inpatient and outpatient hospital charges data spanning 5 years:

| Data Type | Years | Records |
|-----------|-------|---------|
| Inpatient Charges | 2011-2015 | ~500k+ |
| Outpatient Charges | 2011-2015 | ~300k+ |
| Hospital Info | - | 5k+ hospitals |

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white)

## 📁 Project Structure

```
HospitalData/
├── main.ipynb                    # Data loading notebook
├── main.py                       # Script version
├── hospital_general_info.csv     # Hospital metadata
├── inpatient_charges_*.csv       # Inpatient data (2011-2015)
└── outpatient_charges_*.csv      # Outpatient data (2011-2015)
```

## 🚀 Usage

```python
# Run the Jupyter notebook
jupyter notebook main.ipynb
```

The notebook:
1. Loads CSV files into Pandas DataFrames
2. Creates SQLite database (`hospital.db`)
3. Stores all tables for SQL querying

## 📈 Tables Created

- `hospital_general_info` - Hospital metadata
- `inpatient_charges_2011` through `inpatient_charges_2015`
- `outpatient_charges_2011` through `outpatient_charges_2015`

## 📝 License

MIT
