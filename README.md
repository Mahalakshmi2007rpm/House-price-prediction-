# House Price Prediction - Regression Model Comparison

A comprehensive machine learning project for predicting house prices using Linear Regression, Random Forest, and Gradient Boosting models.

## 📋 Project Overview

This project demonstrates a complete machine learning workflow:
- **Exploratory Data Analysis (EDA)**: Understanding data patterns and relationships
- **Data Preprocessing**: Handling missing values and outliers
- **Feature Engineering**: Creating meaningful features through transformations
- **Model Comparison**: Training and comparing three regression models
- **Model Evaluation**: RMSE, MAE, R² metrics and residual analysis
- **Model Deployment**: Saving and loading models for predictions

## 📊 Dataset

**Source**: [Kaggle House Price Prediction Dataset](https://www.kaggle.com/datasets/bhanupratapbiswas/house-price-prediction)

### Setup Instructions

1. **Download the Dataset**:
   - Visit: https://www.kaggle.com/datasets/bhanupratapbiswas/house-price-prediction
   - Download the CSV file
    - Place it in the `data/` folder as `house_price.csv` or `data.csv`

2. **Project Structure**:
```
house price prediction/
├── notebooks/
│   └── house_price_prediction.ipynb    # Main notebook
├── data/
│   ├── house_price.csv                 # Preferred dataset filename
│   └── data.csv                        # Also supported by notebook/predict script
├── models/
│   ├── best_model_*.pkl               # Trained model
│   ├── scaler.pkl                     # Feature scaler
│   ├── feature_names.pkl              # Feature names
│   └── model_metadata.json            # Model metadata
└── README.md                           # This file
```

## 🚀 Installation & Setup

### 1. Prerequisites
- Python 3.7 or higher
- pip or conda package manager

### 2. Create Virtual Environment (Optional but Recommended)

**Using venv**:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

**Using conda**:
```bash
conda create -n house-price python=3.9
conda activate house-price
```

### 3. Install Required Packages

```bash
pip install -r requirements.txt
```

**Or install packages individually**:
```bash
pip install jupyter pandas numpy scikit-learn matplotlib seaborn joblib scipy
```

### 4. Package Versions

```
pandas>=1.3.0
numpy>=1.21.0
scikit-learn>=0.24.0
matplotlib>=3.4.0
seaborn>=0.11.0
jupyter>=1.0.0
joblib>=1.0.0
scipy>=1.7.0
```

## 📚 Running the Notebook

### 1. Launch Jupyter Notebook
```bash
jupyter notebook
```

### 2. Open the Notebook
- Navigate to `notebooks/house_price_prediction.ipynb`
- Click to open it in Jupyter

### 3. Execute Cells
- Run cells sequentially from top to bottom
- **Important**: Ensure `data/house_price.csv` or `data/data.csv` is present before running

### 4. Expected Output
- EDA visualizations and statistics
- Model training progress
- Performance metrics and comparison charts
- Residual analysis plots
- Saved model artifacts in `models/` folder

## 📈 Model Comparison Results

The notebook compares three regression models:

| Model | Test RMSE | Test MAE | Test R² |
|-------|-----------|----------|---------|
| Linear Regression | - | - | - |
| Random Forest | - | - | - |
| Gradient Boosting | - | - | - |

*(Results will be populated after running the notebook)*

## 🔍 Key Sections in the Notebook

1. **Load and Explore Dataset** - Data shape, types, and basic statistics
2. **Exploratory Data Analysis** - Visualizations and correlation analysis
3. **Data Preprocessing** - Handling missing values
4. **Feature Engineering** - Log transformations and polynomial features
5. **Feature Scaling and Encoding** - Standardization and categorical encoding
6. **Train-Test Split** - 80-20 split with reproducible random state
7. **Linear Regression** - Baseline model
8. **Random Forest** - Ensemble tree-based model
9. **Gradient Boosting** - Sequential ensemble model
10. **Model Evaluation** - Comprehensive comparison of all models
11. **Residual Analysis** - Assessing model assumptions and diagnostics
12. **Save Model** - Persisting model and preprocessing objects
13. **Make Predictions** - Demonstrating how to use the saved model

## 💾 Saved Artifacts

The notebook automatically saves the following files in `models/`:

1. **best_model_*.pkl** - The best performing model
2. **scaler.pkl** - StandardScaler for feature normalization
3. **feature_names.pkl** - List of feature names (for ensuring correct feature order)
4. **model_metadata.json** - Model performance metrics and metadata

## 🔮 Making Predictions with Saved Model

### Load and Use the Model
```python
import joblib
import json
import pandas as pd

# Load saved artifacts
with open('models/model_metadata.json', 'r', encoding='utf-8') as f:
    metadata = json.load(f)

model_path = f"models/best_model_{metadata['model_name'].lower().replace(' ', '_')}.pkl"
model = joblib.load(model_path)
scaler = joblib.load('models/scaler.pkl')
feature_names = joblib.load('models/feature_names.pkl')

# For direct CLI predictions on raw CSV data, use:
# python predict.py --input data.csv --output predictions.csv
```

### Run Predictions from Command Line
```bash
python predict.py --input data.csv --output predictions.csv
```

Notes:
- If `data.csv` is not in the project root, the script automatically tries `data/data.csv`.
- The script now preprocesses raw input data (feature engineering + one-hot alignment + scaling) before prediction.

### Using the Custom Prediction Function
The notebook includes a `predict_house_price()` function that handles preprocessing automatically:

```python
prediction = predict_house_price(
    input_data=new_data,
    model=loaded_model,
    scaler=loaded_scaler,
    feature_names=loaded_feature_names
)
```

## 📊 Evaluation Metrics

### RMSE (Root Mean Squared Error)
- Measures average magnitude of prediction errors
- Lower is better
- In same units as target variable

### MAE (Mean Absolute Error)
- Average absolute difference between actual and predicted values
- Less sensitive to outliers than RMSE
- Easier to interpret

### R² (R-Squared)
- Coefficient of determination
- Indicates proportion of variance explained by the model
- Ranges from 0 to 1 (higher is better)

## ⚠️ Residual Analysis

The notebook performs residual analysis to check:
1. **Linearity**: Residuals vs predicted values scatter plot
2. **Normality**: Q-Q plot and histogram of residuals
3. **Heteroscedasticity**: Constant variance check
4. **Outliers**: Detection of extreme residuals (>3σ)

## 🐛 Troubleshooting

### Issue: "No module named 'pandas'"
**Solution**: Install the package
```bash
pip install pandas
```

### Issue: "Data file not found"
**Solution**: Ensure `house_price.csv` or `data.csv` is in the `data/` folder
```bash
# Check files
ls data/house_price.csv data/data.csv  # Linux/Mac
dir data\house_price.csv; dir data\data.csv  # Windows PowerShell
```

### Issue: Jupyter kernel crashes
**Solution**: Restart kernel
- In Jupyter: Kernel → Restart
- Or restart the notebook

### Issue: Model file not found in models/
**Solution**: Make sure to run cell 12 (Save the Model) before trying to load

## 📝 Notes

- The notebook uses a fixed random seed (42) for reproducibility
- Missing values are imputed using median (numeric) and mode (categorical)
- Log transformation is applied to skewed features (|skewness| > 1)
- Features are standardized using StandardScaler before model training
- Categorical variables are one-hot encoded

## 🔗 Resources

- [scikit-learn Documentation](https://scikit-learn.org/stable/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Jupyter Notebook Guide](https://jupyter-notebook.readthedocs.io/)
- [Machine Learning Best Practices](https://scikit-learn.org/stable/modules/model_evaluation.html)

## 📄 License

This project is for educational purposes.

## 👨‍💻 Author

Created as a comprehensive machine learning project demonstrating:
- Supervised learning (regression)
- Feature engineering and preprocessing
- Model selection and comparison
- Model evaluation and validation

---

**Last Updated**: 2026-04-21
**Python Version**: 3.7+
**Status**: ✅ Complete and Ready to Use
