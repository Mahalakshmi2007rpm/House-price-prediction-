"""
Example: How to Use the House Price Prediction Model

This script demonstrates various ways to use the trained model for predictions.
"""

import pandas as pd
import numpy as np
from pathlib import Path
import sys

# Add project directory to path (if running from command line)
project_dir = Path(__file__).parent
sys.path.insert(0, str(project_dir))

from predict import HousePricePredictor


def example_1_single_prediction():
    """Example 1: Make a single prediction with a dictionary."""
    print("="*60)
    print("EXAMPLE 1: Single Prediction from Dictionary")
    print("="*60)
    
    # Initialize predictor
    predictor = HousePricePredictor()
    
    # Create sample input (you need to know the required features)
    # This is a placeholder - adjust features based on your dataset
    sample_house = {
        # Add your feature names and values here
        # For example, if your features are:
        # 'sqft': 2000, 'bedrooms': 4, 'bathrooms': 2, etc.
    }
    
    try:
        prediction = predictor.predict_single(sample_house)
        print(f"Predicted Price: ${prediction:,.2f}")
    except ValueError as e:
        print(f"Error: {e}")
        print("\nYou need to provide all required features.")
        print("Run the notebook to see what features are required.")


def example_2_batch_prediction():
    """Example 2: Make predictions on multiple samples from CSV."""
    print("\n" + "="*60)
    print("EXAMPLE 2: Batch Prediction from CSV")
    print("="*60)
    
    # Initialize predictor
    predictor = HousePricePredictor()
    
    # Load data
    input_file = 'data/house_price.csv'  # Adjust path as needed
    
    try:
        df = pd.read_csv(input_file)
        print(f"Loaded {len(df)} samples")
        
        # Make predictions
        predictions = predictor.predict_batch(df)
        
        # Create output dataframe
        results = df.copy()
        results['predicted_price'] = predictions
        
        # Save results
        results.to_csv('predictions.csv', index=False)
        print(f"✓ Predictions saved to predictions.csv")
        
        # Display summary
        print(f"\nPrediction Summary:")
        print(f"  Mean: ${predictions.mean():,.2f}")
        print(f"  Min:  ${predictions.min():,.2f}")
        print(f"  Max:  ${predictions.max():,.2f}")
        
    except FileNotFoundError:
        print(f"Data file not found: {input_file}")


def example_3_using_predict_script():
    """Example 3: Using the command-line predict.py script."""
    print("\n" + "="*60)
    print("EXAMPLE 3: Using predict.py from Command Line")
    print("="*60)
    
    print("""
To use the command-line prediction script:

1. Basic usage:
   python predict.py --input input.csv --output output.csv

2. With custom model directory:
   python predict.py --input input.csv --output output.csv --model-dir models

3. Help:
   python predict.py --help

The input CSV should contain all required features (same as training data).
The output CSV will have all input columns plus a 'predicted_price' column.
    """)


def example_4_api_style_prediction():
    """Example 4: Using the model in an API-style prediction."""
    print("\n" + "="*60)
    print("EXAMPLE 4: API-Style Prediction Function")
    print("="*60)
    
    def create_house_object(**kwargs):
        """Helper function to create house object."""
        return kwargs
    
    predictor = HousePricePredictor()
    
    # Create multiple houses
    houses = [
        create_house_object(
            # Add features here - customize for your dataset
        ),
        create_house_object(
            # Add features here
        ),
    ]
    
    try:
        for i, house in enumerate(houses):
            if house:  # Only if house has features
                prediction = predictor.predict_single(house)
                print(f"House {i+1}: ${prediction:,.2f}")
    except Exception as e:
        print(f"Note: {e}")
        print("Define house features in the create_house_object() calls")


def example_5_integration_with_web_framework():
    """Example 5: Integration with Flask web framework (template)."""
    print("\n" + "="*60)
    print("EXAMPLE 5: Flask Integration (Template)")
    print("="*60)
    
    flask_template = '''
from flask import Flask, request, jsonify
from predict import HousePricePredictor

app = Flask(__name__)
predictor = HousePricePredictor()

@app.route('/predict', methods=['POST'])
def predict():
    """API endpoint for house price prediction."""
    try:
        # Get JSON data from request
        data = request.get_json()
        
        # Make prediction
        prediction = predictor.predict_single(data)
        
        # Return result
        return jsonify({
            'predicted_price': float(prediction),
            'status': 'success'
        })
    
    except ValueError as e:
        return jsonify({
            'error': str(e),
            'status': 'error'
        }), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
    '''
    
    print(flask_template)
    print("""
To use this Flask API:
1. Install Flask: pip install flask
2. Save the above code as app.py
3. Run: python app.py
4. Test with curl or Python requests:
   
   curl -X POST http://localhost:5000/predict \\
     -H "Content-Type: application/json" \\
     -d '{"feature1": value1, "feature2": value2, ...}'
    """)


def main():
    """Run all examples."""
    
    print("\n")
    print("*" * 60)
    print("* HOUSE PRICE PREDICTION - USAGE EXAMPLES")
    print("*" * 60)
    
    example_1_single_prediction()
    example_2_batch_prediction()
    example_3_using_predict_script()
    example_4_api_style_prediction()
    example_5_integration_with_web_framework()
    
    print("\n" + "="*60)
    print("For more examples, check the Jupyter notebook:")
    print("notebooks/house_price_prediction.ipynb")
    print("="*60 + "\n")


if __name__ == '__main__':
    main()
