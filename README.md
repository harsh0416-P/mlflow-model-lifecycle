# MLflow Model Lifecycle Management

An end-to-end machine learning lifecycle demonstration using MLflow, Scikit-learn, SQLite and Python for reproducible business analytics, experiment tracking, model registration and inference.

## Technology Stack

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![MLflow](https://img.shields.io/badge/MLflow-3.18.1-0194E2?style=for-the-badge&logo=mlflow&logoColor=white)
![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-ML-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Analytics-150458?style=for-the-badge&logo=pandas&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

## Project Overview

This project demonstrates how business analytics and machine learning workflows can be tracked, evaluated, registered and reproduced using MLflow.

The system combines exploratory data analysis, Random Forest regression, experiment tracking, model versioning and registered model inference in a standalone environment.

## Key Features

- Reproducible synthetic dataset generation
- Automated data quality analysis
- Business KPI tracking
- MLflow experiment management
- Parameter and metric logging
- Analytical artifact tracking
- Random Forest regression
- Categorical feature preprocessing
- Model registration and versioning
- Automatic selection of the latest ready model
- Registered model inference
- Local SQLite tracking backend

## System Architecture

```mermaid
flowchart TD
    A[Synthetic Data Generator] --> B[Sales Dataset]
    B --> C[Exploratory Data Analysis]
    B --> D[Feature Preprocessing]
    D --> E[Random Forest Training]
    E --> F[Model Evaluation]
    C --> G[MLflow Experiment Tracking]
    F --> G
    F --> H[MLflow Model Registry]
    H --> I[Latest Ready Model]
    I --> J[Prediction Pipeline]
    G --> K[SQLite Tracking Database]
    H --> K
    K --> L[MLflow Dashboard]
```

## Dataset

The project uses a reproducible synthetic business sales dataset generated with a fixed random seed.

| Attribute | Value |
|---|---:|
| Total records | 2,000 |
| Columns | 7 |
| Cities | 6 |
| Product categories | 2 |
| Products | 6 |
| Missing values | 0 |
| Duplicate order IDs | 0 |

### Dataset Schema

| Column | Description |
|---|---|
| order_id | Unique order identifier |
| city | Sales location |
| category | Product category |
| product | Product name |
| quantity | Units purchased |
| unit_price | Synthetic price per unit |
| amount | Total transaction amount |

## Business Analytics Results

| Metric | Result |
|---|---:|
| Total revenue | INR 295,197,245.01 |
| Average order value | INR 147,598.62 |
| Total quantity | 11,061 |
| Unique cities | 6 |
| Unique categories | 2 |
| Top revenue city | Hyderabad |
| Missing values | 0 |
| Duplicate rows | 0 |

These results describe synthetic transactions and should not be interpreted as actual market performance.

## Machine Learning Model

The regression pipeline predicts transaction amounts using product and order information.

### Model Configuration

| Parameter | Value |
|---|---|
| Algorithm | Random Forest Regressor |
| Number of estimators | 100 |
| Random state | 42 |
| Training split | 80% |
| Testing split | 20% |
| Training records | 1,600 |
| Testing records | 400 |
| Target variable | amount |
| Preprocessing | OneHotEncoder |

### Input Features

- City
- Category
- Product
- Quantity

### Model Evaluation

| Metric | Result |
|---|---:|
| Mean Absolute Error | 11,938.14 |
| Root Mean Squared Error | 17,829.07 |
| R-squared | 0.9799 |

The model explains approximately 97.99% of the variance in the synthetic holdout dataset. This is not a classification accuracy score or evidence of real-world forecasting performance.

## MLflow Experiment Tracking

| Experiment | Verified Runs | Status |
|---|---:|---|
| Business_EDA | 2 | FINISHED |
| Sales_Model_Registry | 1 | FINISHED |
| Tracked_EDA_Pipeline | 1 | FINISHED |

### Tracked Information

- Dataset dimensions
- Missing values
- Duplicate records
- Business performance metrics
- Model hyperparameters
- Regression evaluation metrics
- Charts and analytical reports
- Model registration metadata

## Model Registry

| Attribute | Value |
|---|---|
| Model name | SalesAmountPredictionModel |
| Verified version | 1 |
| Registry status | READY |
| Model selection | Latest ready version |
| Backend | SQLite |

The inference script automatically discovers available ready model versions and loads the highest version number.

## Sample Predictions

| City | Product | Quantity | Predicted Amount (INR) |
|---|---|---:|---:|
| Bengaluru | Laptop | 2 | 102,018.33 |
| Mumbai | Mobile | 3 | 63,989.64 |
| Delhi | Chair | 5 | 22,917.64 |

## Repository Structure

```text
mlflow-model-lifecycle/
├── scripts/
│   └── generate_sample_data.py
├── src/
│   ├── experiment_tracking/
│   │   └── mlflow_eda.py
│   ├── model_registry/
│   │   └── model_registry.py
│   └── pipeline/
│       └── tracked_eda_pipeline.py
├── tests/
│   └── test_registered_model.py
├── .gitignore
├── requirements.txt
└── README.md
```

Datasets, tracking databases, trained models and generated artifacts are excluded from version control.

## Installation

Clone the repository:

```bash
git clone https://github.com/harsh0416-P/mlflow-model-lifecycle.git
cd mlflow-model-lifecycle
```

Create a Python environment on Windows:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Usage

Run all commands from the repository root.

### 1. Generate Dataset

```bash
python scripts/generate_sample_data.py
```

### 2. Track Business Analytics

```bash
python src/experiment_tracking/mlflow_eda.py
```

### 3. Train and Register Model

```bash
python src/model_registry/model_registry.py
```

### 4. Execute Registered Model Inference

```bash
python tests/test_registered_model.py
```

### 5. Run Tracked EDA Pipeline

```bash
python src/pipeline/tracked_eda_pipeline.py
```

### 6. Launch MLflow Dashboard

```bash
mlflow ui --backend-store-uri sqlite:///mlflow.db --host 127.0.0.1 --port 5000
```

Open `http://127.0.0.1:5000` in a browser.

## Validation Results

| Validation | Result |
|---|---|
| Python syntax validation | PASS |
| Dependency compatibility | PASS |
| Dataset generation | PASS |
| Experiment execution | PASS |
| Model training | PASS |
| Model registration | PASS |
| Registered model loading | PASS |
| Prediction smoke test | PASS |
| Dynamic model selection | PASS |
| Tracked EDA execution | PASS |
| Artifact generation | PASS |

## Reproducibility

- Fixed dataset generation seed
- Fixed model training seed
- Fixed train-test split
- Pinned direct dependencies
- Explicit local MLflow tracking configuration
- Regenerable datasets and analytical artifacts

## Limitations

- The dataset is synthetic.
- Model performance has not been validated on real business data.
- No baseline model comparison has been performed.
- Cross-validation and hyperparameter optimization are not implemented.
- The prediction smoke test verifies inference execution, not accuracy.
- The latest-version selection has been tested with one registered version.
- The local tracking server is not configured for production deployment.
- Dashboard browser rendering has not been independently verified.

## Future Enhancements

- Baseline model comparison
- Hyperparameter optimization
- Cross-validation
- Model promotion using registry aliases
- Automated regression testing
- FastAPI inference service
- CI/CD integration
- Model drift monitoring
- Production-grade tracking infrastructure

## Author

**Harsh Sanchaniya**

MSc Data Science | Data Analytics | Machine Learning | AI Engineering

GitHub: [harsh0416-P](https://github.com/harsh0416-P)
