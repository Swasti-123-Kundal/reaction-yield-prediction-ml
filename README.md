# Reaction Yield Prediction using Machine Learning

## Overview

This project demonstrates how Machine Learning can be used to predict the yield of a chemical reaction based on key reaction conditions. A Linear Regression model is trained using experimental parameters such as temperature, pressure, catalyst amount, and reaction time to estimate the reaction yield.

The goal of the project is to show how simple ML techniques can assist in **chemical process optimization and reaction analysis**.


## Problem Statement

In chemical engineering, predicting reaction yield under different conditions is important for optimizing processes and reducing experimental cost. Traditional experimentation can be time-consuming, so this project explores a **data-driven approach** using machine learning.

The model learns the relationship between reaction parameters and the resulting yield.

## Dataset

The dataset used in this project contains the following features:

| Feature     | Description                      |
| ----------- | -------------------------------- |
| Temperature | Reaction temperature (K)         |
| Pressure    | Reaction pressure (atm)          |
| Catalyst    | Catalyst concentration           |
| Time        | Reaction time (minutes)          |
| Yield       | Percentage yield of the reaction |

Example dataset:

| Temperature | Pressure | Catalyst | Time | Yield |
| ----------- | -------- | -------- | ---- | ----- |
| 300         | 2        | 0.5      | 60   | 65    |
| 320         | 2.5      | 0.7      | 70   | 72    |
| 340         | 3        | 0.8      | 80   | 78    |
| 360         | 3.5      | 1.0      | 90   | 82    |


## Machine Learning Model

The project uses a **Linear Regression model** to predict the reaction yield.

Steps involved:

1. Create dataset using pandas
2. Split data into training and testing sets
3. Train the Linear Regression model
4. Predict yield for test data
5. Evaluate model performance using R² score
6. Visualize actual vs predicted results using a scatter plot


## Technologies Used

* Python
* Pandas
* Scikit-learn
* Matplotlib
* VS Code
* 
## Project Structure


Reaction-Yield-Prediction-ML
│
├── reaction_prediction.py
└── README.md


## How to Run the Project

### 1. Clone the repository
```
git clone https://github.com/Swasti-123-Kundal/reaction-yield-prediction-ml.git
---
### 2. Install required libraries


pip install pandas scikit-learn matplotlib


### 3. Run the script


python reaction_prediction.py


The script will:

* Train the machine learning model
* Predict reaction yield
* Display model accuracy
* Generate a scatter plot of actual vs predicted yield



## Model Performance

The model performance is evaluated using the **R² Score**.

Example output:


Actual Yield: [72, 88]
Predicted Yield: [69.68, 88.40]
Model Accuracy (R2 Score): 0.95


An R² score close to **1** indicates that the model predictions are close to the actual values.



## Visualization

The scatter plot compares actual and predicted yields.

* X-axis → Actual Yield
* Y-axis → Predicted Yield

Points closer to the diagonal line indicate better prediction accuracy.


## Applications

This type of model can be useful for:

* Chemical reaction optimization
* Process parameter tuning
* Catalyst performance analysis
* Reducing experimental trials
* Data-driven chemical engineering research

