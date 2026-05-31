from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

# Load the trained Random Forest model, scaler, and label encoder
rf_model = joblib.load('gb_model.pkl')
scaler = joblib.load('scaler.pkl')
label_encoder = joblib.load('label_encoder.pkl')

# Prediction function
def condition(Aspect, Curvature, Earthquake, Elevation, Flow, Lithology, NDVI, NDWI, Plan, Precipitation, Profile, Slope):
    new_data = pd.DataFrame({
        'Aspect': [Aspect],
        'Curvature': [Curvature],
        'Earthquake': [Earthquake],
        'Elevation': [Elevation],
        'Flow': [Flow],
        'Lithology': [Lithology],
        'NDVI': [NDVI],
        'NDWI': [NDWI],
        'Plan': [Plan],
        'Precipitation': [Precipitation],
        'Profile': [Profile],
        'Slope': [Slope],
    })

    new_data_scaled = scaler.transform(new_data)
    prediction = rf_model.predict(new_data_scaled)
    result = label_encoder.inverse_transform(prediction)

    return result[0]

# Routes
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get form values
        values = [float(request.form.get(field)) for field in [
            'Aspect', 'Curvature', 'Earthquake', 'Elevation', 'Flow', 'Lithology',
            'NDVI', 'NDWI', 'Plan', 'Precipitation', 'Profile', 'Slope'
        ]]

        result = condition(*values)

        if result == 0:
            output = "Land Slide Detected"
        else:
            output = "Land Slide Not Detected"

        return render_template('index.html', prediction_text=output)
    
    except Exception as e:
        return render_template('index.html', prediction_text=f"Error: {str(e)}")

if __name__ == '__main__':
    app.run(debug=True)
