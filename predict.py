"""
House Price Prediction - Inference Script

This script loads the trained model and makes predictions on new data.
Usage: python predict.py --input data.csv --output predictions.csv
"""

import argparse
import json
import sys
import joblib
import pandas as pd
import numpy as np
from pathlib import Path


class HousePricePredictor:
    """Loads and uses the saved house price prediction model."""
    
    def __init__(self, model_dir='models'):
        """
        Initialize the predictor by loading saved artifacts.
        
        Parameters:
        -----------
        model_dir : str
            Directory containing saved model and preprocessing objects
        """
        self.model_dir = Path(model_dir)

        required_files = [
            self.model_dir / 'model_metadata.json',
            self.model_dir / 'scaler.pkl',
            self.model_dir / 'feature_names.pkl',
        ]

        missing_required = [str(path) for path in required_files if not path.exists()]
        if missing_required:
            raise FileNotFoundError(
                "Missing model artifacts. Expected files:\n"
                + "\n".join(missing_required)
                + "\n\nRun the training notebook first to generate files in the models folder."
            )
        
        # Load metadata
        metadata_path = self.model_dir / 'model_metadata.json'
        with open(metadata_path, 'r', encoding='utf-8') as f:
            self.metadata = json.load(f)
        
        # Load model and preprocessing objects
        model_path = self.model_dir / f"best_model_{self.metadata['model_name'].lower().replace(' ', '_')}.pkl"
        if not model_path.exists():
            raise FileNotFoundError(
                f"Model file not found: {model_path}\n"
                "Run the training notebook again to save the best model file."
            )

        self.model = joblib.load(model_path)
        self.scaler = joblib.load(self.model_dir / 'scaler.pkl')
        self.feature_names = joblib.load(self.model_dir / 'feature_names.pkl')
        
        print(f"✓ Model loaded: {self.metadata['model_name']}")
        print(f"✓ Test RMSE: {self.metadata['test_rmse']:.4f}")
        print(f"✓ Test R²: {self.metadata['test_r2']:.4f}")
    
    def predict(self, input_data):
        """
        Make predictions on input data.
        
        Parameters:
        -----------
        input_data : pd.DataFrame or dict
            Input features (dict will be converted to DataFrame)
        
        Returns:
        --------
        np.ndarray : Predicted prices
        """
        
        # Convert dict to DataFrame if necessary
        if isinstance(input_data, dict):
            input_df = pd.DataFrame([input_data])
        else:
            input_df = input_data.copy()

        input_df = self._prepare_features(input_df)

        # Make predictions
        return self.model.predict(input_df)

    def _prepare_features(self, input_df):
        """Prepare raw input data to match the trained feature layout."""

        prepared_df = input_df.copy()

        # Recreate simple engineered numeric features used during training.
        numeric_base_cols = prepared_df.select_dtypes(include=[np.number]).columns.tolist()

        for col in numeric_base_cols:
            log_col = f'{col}_log'
            if log_col in self.feature_names and log_col not in prepared_df.columns and (prepared_df[col] > 0).all():
                prepared_df[log_col] = np.log1p(prepared_df[col])

        squared_candidates = [name for name in self.feature_names if name.endswith('_squared')]
        for squared_col in squared_candidates:
            base_col = squared_col[:-8]
            if base_col in prepared_df.columns and squared_col not in prepared_df.columns:
                prepared_df[squared_col] = prepared_df[base_col] ** 2

        if 'feature_interaction' in self.feature_names and 'feature_interaction' not in prepared_df.columns:
            if len(numeric_base_cols) >= 2:
                prepared_df['feature_interaction'] = prepared_df[numeric_base_cols[0]] * prepared_df[numeric_base_cols[1]]

        # One-hot encode categorical columns to match training behavior.
        categorical_cols = prepared_df.select_dtypes(include=['object']).columns.tolist()
        if categorical_cols:
            prepared_df = pd.get_dummies(prepared_df, columns=categorical_cols, drop_first=True)

        # Add any missing training columns as zeros, then align to training order.
        for feature_name in self.feature_names:
            if feature_name not in prepared_df.columns:
                prepared_df[feature_name] = 0

        prepared_df = prepared_df[self.feature_names]

        # Scale the numeric columns that existed during training.
        numeric_features = prepared_df.select_dtypes(include=[np.number]).columns.tolist()
        if numeric_features:
            prepared_df[numeric_features] = self.scaler.transform(prepared_df[numeric_features])

        return prepared_df
    
    def predict_single(self, input_dict):
        """
        Make a prediction for a single sample.
        
        Parameters:
        -----------
        input_dict : dict
            Features as a dictionary
        
        Returns:
        --------
        float : Predicted price
        """
        prediction = self.predict(input_dict)[0]
        return prediction
    
    def predict_batch(self, input_df):
        """
        Make predictions on a batch of samples.
        
        Parameters:
        -----------
        input_df : pd.DataFrame
            DataFrame with multiple samples
        
        Returns:
        --------
        np.ndarray : Array of predictions
        """
        return self.predict(input_df)


def main():
    """Main function for command-line usage."""
    
    parser = argparse.ArgumentParser(
        description='Make house price predictions using the trained model'
    )
    parser.add_argument('--input', type=str, required=True,
                        help='Input CSV file with house features')
    parser.add_argument('--output', type=str, default='predictions.csv',
                        help='Output CSV file for predictions')
    parser.add_argument('--model-dir', type=str, default='models',
                        help='Directory containing saved model')
    
    args = parser.parse_args()
    
    try:
        # Load predictor
        print("Loading model...")
        predictor = HousePricePredictor(model_dir=args.model_dir)

        # Load input data
        input_path = Path(args.input)
        if not input_path.exists():
            fallback_input = Path('data') / args.input
            if fallback_input.exists():
                input_path = fallback_input
                print(f"Input not found at {args.input}. Using {input_path} instead.")
            else:
                raise FileNotFoundError(
                    f"Input file not found: {args.input}\n"
                    "Provide a valid CSV path with --input."
                )

        print(f"Loading data from {input_path}...")
        input_df = pd.read_csv(input_path)
        print(f"✓ Loaded {len(input_df)} samples")

        # Make predictions
        print("Making predictions...")
        predictions = predictor.predict_batch(input_df)

        # Save predictions
        output_df = input_df.copy()
        output_df['predicted_price'] = predictions
        output_df.to_csv(args.output, index=False)

        print(f"✓ Predictions saved to {args.output}")
        print(f"\nPrediction Summary:")
        print(f"  Mean: ${predictions.mean():,.2f}")
        print(f"  Min:  ${predictions.min():,.2f}")
        print(f"  Max:  ${predictions.max():,.2f}")
        print(f"  Std:  ${predictions.std():,.2f}")
    except Exception as exc:
        print("\nPrediction failed.")
        print(str(exc))
        print("\nHow to fix:")
        print("1. Run notebooks/house_price_prediction.ipynb to train and save model artifacts.")
        print("2. Confirm models/model_metadata.json exists.")
        print("3. Retry: python predict.py --input <your_input.csv> --output predictions.csv")
        sys.exit(1)


if __name__ == '__main__':
    main()
