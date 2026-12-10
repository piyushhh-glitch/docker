import time
import pandas as pd
import mysql.connector
from sklearn.tree import DecisionTreeClassifier

# MySQL ready hone tak retry
while True:
    try:
        connection = mysql.connector.connect(
            host="mysql-db",
            user="root",
            password="secret-pass",
            database="ml_db"
        )
        break
    except mysql.connector.Error:
        print("MySQL starting...")
        time.sleep(3)

cursor = connection.cursor()

# Table create
cursor.execute("""
CREATE TABLE IF NOT EXISTS iris_data (
    sepal_length FLOAT,
    sepal_width FLOAT,
    petal_length FLOAT,
    petal_width FLOAT,
    species VARCHAR(30)
)
""")

# Sample data insert
cursor.execute("SELECT COUNT(*) FROM iris_data")
count = cursor.fetchone()[0]

if count == 0:
    data = [
        (5.1, 3.5, 1.4, 0.2, "setosa"),
        (4.9, 3.0, 1.4, 0.2, "setosa"),
        (6.4, 3.2, 4.5, 1.5, "versicolor"),
        (6.9, 3.1, 4.9, 1.5, "versicolor"),
        (6.3, 3.3, 6.0, 2.5, "virginica"),
        (5.8, 2.7, 5.1, 1.9, "virginica")
    ]

    cursor.executemany(
        "INSERT INTO iris_data VALUES (%s, %s, %s, %s, %s)",
        data
    )
    connection.commit()

# MySQL se data read
df = pd.read_sql("SELECT * FROM iris_data", connection)
connection.close()

print("Data from MySQL:")
print(df)

# Model training
X = df[
    ["sepal_length", "sepal_width", "petal_length", "petal_width"]
]

y = df["species"]

model = DecisionTreeClassifier()
model.fit(X, y)

# Prediction
sample = [[5.0, 3.4, 1.5, 0.2]]
prediction = model.predict(sample)

print("Prediction:", prediction[0])