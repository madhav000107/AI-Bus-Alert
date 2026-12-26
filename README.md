# BusAlert AI – School Bus Delay Predictor

**AI Capstone Project · Artificial Intelligence (Subject Code 843) · Class XII · Session 2026–27**

BusAlert AI predicts whether the school bus will be **On Time** or **Late**, so parents and students don't have to wait at the bus stop without knowing. It uses machine learning (a Decision Tree) and is **80% accurate** on test trips.

| | |
|---|---|
| **Student** | Madhav Khandelwal (Roll No. 18) |
| **School** | Apeejay School |
| **Teacher Guide** | Anuradha Mittal |
| **Domain** | Statistical Data |
| **AI type** | Supervised learning (classification) |
| **SDGs** | SDG 11 – Sustainable Cities and Communities · SDG 4 – Quality Education |

## The problem

Every morning, students wait at bus stops. On rainy days or in heavy traffic the bus is often late, but nobody knows in advance. Students stand outside for a long time, and parents keep calling the driver.

**Problem statement:** How can we help parents and students know in advance if the school bus will be late, so they can cut their waiting time at the stop?

## How it works

1. The transport in-charge enters 4 facts about today's trip:
   - **Rain:** 0 = No, 1 = Yes
   - **Traffic:** 1 = Low, 2 = Medium, 3 = High
   - **Distance:** route length, 3 to 20 km
   - **Stops:** number of stops, 4 to 15
2. The trained Decision Tree predicts **On Time** or **Late**.
3. If Late, the program prints a ready message for parents: *"The bus may be late today. Please wait at the stop."*

## Data

`bus_data.csv` has **150 bus trips** (76 Late, 74 On Time). It is a **sample dataset** made by `make_sample_data.py`, based on what our bus driver and transport in-charge said: rain and heavy traffic cause most delays.

| Condition | Trips that were late |
|---|---|
| Rain | 46 of 53 |
| No rain | 30 of 97 |
| High traffic | 13 of 15 |

![Bus status by traffic level](graph_traffic.png)

## Model and results

- **Algorithm:** `DecisionTreeClassifier(max_depth=3)` from scikit-learn
- **Split:** 80% training (120 trips), 20% testing (30 trips)
- **Accuracy:** **80%** (24 of 30 test trips correct)

| | Predicted On Time | Predicted Late |
|---|---|---|
| **Actual On Time** | 13 | 2 |
| **Actual Late** | 4 | 11 |

**Rules the tree learned:** Rain → Late. No rain + high traffic → Late. Otherwise → On Time.

**Most important factors:** Rain (59%), Traffic (29%), Stops (12%), Distance (0%).

## How to run it (Google Colab)

1. Open [colab.research.google.com](https://colab.research.google.com) and create a new notebook.
2. Click the folder icon and upload `bus_data.csv`.
3. Paste the code from `busalert.py` into a cell and press Run.
4. Answer the 4 questions. Example:

```
Is it raining? (1 = Yes, 0 = No): 1
Traffic (1 = Low, 2 = Medium, 3 = High): 3
Route distance in whole km (3 to 20): 15
Number of stops (4 to 15): 12
Prediction: Late
Message to parents: The bus may be late today. Please wait at the stop.
```

**Libraries:** pandas, matplotlib, scikit-learn

## Files

| File | What it is |
|---|---|
| `busalert.py` | Main program: trains, tests and predicts |
| `make_sample_data.py` | Creates the 150-trip sample dataset |
| `bus_data.csv` | The dataset |
| `graph_traffic.png` | Graph of late and on-time trips by traffic |
| `BusAlert_AI_Capstone_Madhav_Khandelwal.docx` | Full project report |

## Ethics

- No student names, phone numbers or bus locations are stored.
- The message only says the bus "may be late"; it never blames the driver.
- The school decides whether to send the message.

## Future scope

Real trip records, live traffic from a map app, GPS bus tracking, and automatic SMS alerts to parents.

## Acknowledgement

Thanks to my teacher guide Ms. Anuradha Mittal, our Principal, the school transport in-charge and bus drivers, and the parents and classmates who helped test BusAlert AI.
