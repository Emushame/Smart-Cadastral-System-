# Smart Cadastral System

An Intelligent Cadastral Valuation System using Machine Learning and Business Intelligence.

## Objectives

- Generate realistic cadastral datasets
- Predict cadastral values using Machine Learning
- Visualize cadastral information
- Support decision-making in land management

## Technologies

- Python
- Pandas
- NumPy
- Scikit-Learn
- XGBoost
- Streamlit
- SQL Server
- Power BI

## Usage

Install dependencies:

```powershell
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

Generate the full dataset and save CSV files:

```powershell
python -m generator.generate_all
```

Generate only specific entities:

```powershell
python -m generator.generate_all --entities owners parcels
```

Generate without saving CSV files:

```powershell
python -m generator.generate_all --no-save
```

Run unit tests:

```powershell
pytest
```

Author:
Édouard Mushame