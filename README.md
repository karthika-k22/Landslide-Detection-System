Landslide Detection System using Machine Learning:
An end-to-end Machine Learning solution designed to predict landslide hazards based on geographical, geological, and environmental factors. By analyzing structural and environmental data points, this system provides accurate classifications to assist in early warning and risk mitigation.

📌 Project Overview:
Landslides pose serious threats to infrastructure safety and human lives. This repository contains the code for training, evaluating, and deploying a lightweight, highly accurate predictive model using Gradient Boosting and Random Forest Classifiers. The target deployment focuses on model optimization suitable for edge-hardware configurations.  

📊 Dataset Architecture:
The model trains on dataset.csv, which consists of 1,212 data points evenly distributed across localized target classes:  
0: Landslide Not Detected  
1: Landslide Detected  

Features Analyzed:
The model utilizes 12 environmental and geospatial attributes:  
1) Aspect: Slope orientation angle.
2) Curvature: Topographical surface curvature.
3) Earthquake: Local seismic hazard activity index.
4) Elevation: Altitude relative to sea level.
5) Flow: Hydrological flow accumulation indices.
6) Lithology: Rock type and geological structural properties.
7) NDVI: Normalized Difference Vegetation Index (measures live green vegetation surface presence).
8) NDWI: Normalized Difference Water Index (liquid water moisture monitoring).
9) Plan: Planform curvature of the terrain.
10) Precipitation: Local rainfall metrics.
11) Profile: Profile curvature across the slope.
12) Slope: Total incline angle of the landscape.

📈 Model Performance:
Multiple classification frameworks were built and evaluated using standard dataset splits. Features were scaled using a MinMaxScaler bound within an operational spectrum of [0, 1] to standardize disparate geo-sensor measurements.  
Machine Learning Model                Evaluation Accuracy
Random Forest Classifier                          76.95%  
Gradient Boosting Classifier (Primary)            79.01%  

Gradient Boosting Classification Performance:
Plaintext              
               precision    recall  f1-score   support

           0       0.87      0.75      0.80       138
           1       0.72      0.85      0.78       105

    accuracy                           0.79       243

🛠️ File Structure:
1) dataset.csv — Raw training dataset containing sensor and terrain features.  
2) gb_model.pkl — Trained production Gradient Boosting Classifier model binary.  
3) scaler.pkl — Trained MinMaxScaler object for pipeline preprocessing consistency.  
4) label_encoder.pkl — Output label converter mapping indices back to target labels.  
5) predict.py — Command Line Interface (CLI) application for real-time risk classification inference.  

🚀 Getting Started:
1) Prerequisites: Ensure your local development environment has the following Python libraries installed:  
Bash
pip install pandas numpy scikit-learn joblib
2) Installation & Repository Setup: Clone your newly initialized repository, move your local files into the directory, and sync with GitHub:
Bash
git clone https://github.com/karthika-k22/Landslide-Detection-System.git
cd Landslide-Detection-System
git add .
git commit -m "Initial commit: Add Landslide ML prediction architecture"
git push -u origin main

💻 Running the Prediction Engine:
Execute the pipeline prediction script using the terminal. The script loads the preprocessing configuration and automatically scales real-time feature matrices before running inference:  
Bash
python predict.py

Interactive CLI Prompt Example:
Enter the following parameters for prediction:
Aspect: 10
Curvature: 1
Earthquake: 1
Elevation: 1
Flow: 1
Lithology: 1
NDVI: 1
NDWI: 1
Plan: 1
Precipitation: 1
Profile: 1
Slope: 1
Predicted Result: Land Slide Detected

🗺️ Roadmap & Edge Deployment Focus:  
[x] Clean data structure and perform Exploratory Data Analysis (EDA).  
[x] Benchmark Random Forest vs. Gradient Boosting models.  
[ ] Convert .pkl models to specialized configurations for Microcontroller Deployment (Edge AI Optimization).
[ ] Integrate real-time edge geo-sensors for automated structural and physical environmental monitoring.
