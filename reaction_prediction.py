import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
import matplotlib.pyplot as plt

# Dataset (chemical reaction conditions)
data = {
    "Temperature":[300,320,340,360,380,400,420,440],
    "Pressure":[2,2.5,3,3.5,4,4.5,5,5.5],
    "Catalyst":[0.5,0.7,0.8,1.0,1.1,1.3,1.5,1.7],
    "Time":[60,70,80,90,100,110,120,130],
    "Yield":[65,72,78,82,85,88,90,93]
}

# Convert to DataFrame
df = pd.DataFrame(data)

# Features (inputs)
X = df[["Temperature","Pressure","Catalyst","Time"]]

# Target (output)
y = df["Yield"]

# Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Predict yield
predictions = model.predict(X_test)

# Print results
print("Actual Yield:", list(y_test))
print("Predicted Yield:", predictions)

# Model accuracy
score = r2_score(y_test, predictions)
print("Model Accuracy (R2 Score):", score)

# Plot graph
plt.scatter(y_test, predictions)
plt.xlabel("Actual Yield")
plt.ylabel("Predicted Yield")
plt.title("Reaction Yield Prediction")
plt.show()