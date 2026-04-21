# QUICKSTART Guide

Get up and running in 5 minutes!

## Step 1: Download Dataset

1. Visit: https://www.kaggle.com/datasets/bhanupratapbiswas/house-price-prediction
2. Download the CSV file
3. Save to: `data/house_price.csv`

## Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 3: Run the Notebook

```bash
jupyter notebook notebooks/house_price_prediction.ipynb
```

Then click "Run all cells" or run cells one by one.

## Step 4: Make Predictions

### Option A: Using Python
```python
from predict import HousePricePredictor

predictor = HousePricePredictor()
price = predictor.predict_single({'feature1': value1, 'feature2': value2, ...})
print(f"Predicted Price: ${price:,.2f}")
```

### Option B: Using Command Line
```bash
python predict.py --input data/test.csv --output predictions.csv
```

### Option C: Using the Notebook
Scroll to Section 13 in the notebook for a complete example.

## Expected Output

After running the notebook, you'll get:
- ✓ EDA visualizations
- ✓ Model comparison charts
- ✓ Residual analysis plots
- ✓ Trained model saved in `models/`
- ✓ Performance metrics (RMSE, MAE, R²)

## File Structure After Running

```
house price prediction/
├── data/
│   └── house_price.csv              # Your downloaded data
├── models/
│   ├── best_model_*.pkl             # ✓ Created by notebook
│   ├── scaler.pkl                   # ✓ Created by notebook
│   ├── feature_names.pkl            # ✓ Created by notebook
│   └── model_metadata.json          # ✓ Created by notebook
├── notebooks/
│   └── house_price_prediction.ipynb
├── requirements.txt
├── README.md
├── predict.py
├── examples.py
└── QUICKSTART.md
```

## Common Commands

### View dataset info
```bash
python -c "import pandas as pd; df = pd.read_csv('data/house_price.csv'); print(df.info())"
```

### Check package versions
```bash
pip freeze | grep -E "pandas|numpy|scikit-learn"
```

### Batch prediction on test data
```bash
python predict.py --input data/test_data.csv --output predictions.csv
```

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "No module named 'pandas'" | `pip install pandas` |
| Data file not found | Download from Kaggle and place in `data/` |
| Kernel crashes | Restart Jupyter kernel |
| Model not found | Run notebook cell 12 first |

## Next Steps

1. **Explore the data**: Check Section 2 (EDA) in notebook
2. **Understand preprocessing**: Check Section 3-5
3. **Compare models**: Check Section 10
4. **Make predictions**: Check Section 13
5. **Deploy model**: Use `predict.py` or `examples.py`

## Need More Help?

- Full documentation: See `README.md`
- Code examples: See `examples.py`
- API usage: See `predict.py`
- Notebook: See `notebooks/house_price_prediction.ipynb`

---
**Ready to predict house prices!** 🏠
