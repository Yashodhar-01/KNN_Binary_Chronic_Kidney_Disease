
import pickle
import numpy as np
import pandas as pd

from flask import Flask, render_template, request

app = Flask(__name__)

# Load trained KNN model
with open("KNN_CKD_Model.pkl", "rb") as f:
    model = pickle.load(f)


# Features in the same order used during model training
FEATURES = [
    'age', 'bp', 'sg', 'al', 'su',
    'rbc', 'pc', 'pcc', 'ba',
    'bgr', 'bu', 'sc', 'sod', 'pot',
    'hemo', 'pcv', 'wc', 'rc',
    'htn', 'dm', 'cad', 'appet', 'pe', 'ane'
]


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():

    try:
        # Numeric columns
        numeric_features = [
            'age', 'bp', 'sg', 'al', 'su',
            'bgr', 'bu', 'sc', 'sod', 'pot',
            'hemo', 'pcv', 'wc', 'rc'
        ]

        # Categorical columns
        categorical_features = [
            'rbc', 'pc', 'pcc', 'ba',
            'htn', 'dm', 'cad', 'appet', 'pe', 'ane'
        ]

        input_data = {}

        # Get numeric values
        for col in numeric_features:
            value = request.form.get(col, '').strip()
            input_data[col] = float(value) if value else np.nan

        # Get categorical values
        for col in categorical_features:
            input_data[col] = request.form.get(col, '').strip().lower()

        # Apply the same mappings used in Jupyter Notebook
        input_data['appet'] = {
            'good': 0,
            'poor': 1
        }.get(input_data['appet'], np.nan)

        for col in ['rbc', 'pc']:
            input_data[col] = {
                'normal': 0,
                'abnormal': 1
            }.get(input_data[col], np.nan)

        for col in ['pcc', 'ba']:
            input_data[col] = {
                'present': 1,
                'notpresent': 0
            }.get(input_data[col], np.nan)

        for col in ['htn', 'dm', 'cad', 'pe', 'ane']:
            input_data[col] = {
                'yes': 1,
                'no': 0
            }.get(input_data[col], np.nan)

        # Arrange input in exact feature order
        features = pd.DataFrame(
            [[input_data[col] for col in FEATURES]],
            columns=FEATURES
        )

        # Predict
        prediction = model.predict(features)[0]

        if prediction == 1:
            prediction_text = "Patient is Having Chronic Kidney Disease"
            prediction_class = "positive"
        else:
            prediction_text = "Patient has No Chronic Kidney Disease"
            prediction_class = "negative"

        return render_template(
            'index.html',
            prediction_text=prediction_text,
            prediction_class=prediction_class
        )

    except Exception as e:
        return render_template(
            'index.html',
            prediction_text="Error: " + str(e),
            prediction_class="neutral"
        )


if __name__ == '__main__':
    app.run(debug=True)
