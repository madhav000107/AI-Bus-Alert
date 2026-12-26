# BusAlert AI - School Bus Delay Predictor
# Rain: 0 = No, 1 = Yes    Traffic: 1 = Low, 2 = Medium, 3 = High

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score, confusion_matrix

# Step 1: Load the data
data = pd.read_csv("bus_data.csv")
print(data.head())
print(data["Status"].value_counts())

# Step 2: Graph - late trips for each traffic level
pd.crosstab(data["Traffic"], data["Status"]).plot(kind="bar", color=["#d9534f", "#5cb85c"])
plt.title("Bus status by traffic (1 = Low, 2 = Medium, 3 = High)")
plt.xlabel("Traffic")
plt.ylabel("Number of trips")
plt.xticks(rotation=0)
plt.savefig("graph_traffic.png")
plt.show()

# Step 3: Inputs (X) and output (y)
X = data[["Rain", "Traffic", "Distance_km", "Stops"]]
y = data["Status"]

# Step 4: Split - 80% train, 20% test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1)

# Step 5: Train the model
model = DecisionTreeClassifier(max_depth=3, random_state=1)
model.fit(X_train, y_train)

# Step 6: Test the model
y_pred = model.predict(X_test)
print("Accuracy:", round(accuracy_score(y_test, y_pred) * 100, 2), "%")
print(confusion_matrix(y_test, y_pred, labels=["On Time", "Late"]))
print(export_text(model, feature_names=list(X.columns)))


# Step 7: Predict for today's trip
def ask(question, low, high):
    # Keeps asking until the user types a whole number between low and high
    while True:
        answer = input(question)
        if answer.strip().isdigit() and low <= int(answer) <= high:
            return int(answer)
        print("Please type a number from", low, "to", high)


print("\n--- BusAlert AI ---")
rain = ask("Is it raining? (1 = Yes, 0 = No): ", 0, 1)
traffic = ask("Traffic (1 = Low, 2 = Medium, 3 = High): ", 1, 3)
distance = ask("Route distance in whole km (3 to 20): ", 3, 20)
stops = ask("Number of stops (4 to 15): ", 4, 15)

today = pd.DataFrame([[rain, traffic, distance, stops]], columns=X.columns)
result = model.predict(today)[0]
print("Prediction:", result)
if result == "Late":
    print("Message to parents: The bus may be late today. Please wait at the stop.")
else:
    print("Message to parents: The bus is expected on time.")
