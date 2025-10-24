import pandas as pd
import psycopg2
import numpy as np

# Excel file read karo
file_path = "Rent_A_Car_Data.xlsx"
df = pd.read_excel(file_path)

# Replace NaN with None (Python NULL)
df = df.replace({np.nan: None})

# PostgreSQL connection
conn = psycopg2.connect(
    host="localhost",
    database="EliteVehicles",
    user="postgres",
    password="oracle",
    port=5432
)

cur = conn.cursor()

# Create table agar exist nahi karta
cur.execute("""
    CREATE TABLE IF NOT EXISTS EVDATA (
        Car_ID INT PRIMARY KEY,
        Car_Name VARCHAR(100),
        Model INT,
        Rent_Per_Day INT,
        Availability VARCHAR(20),
        Customer_Name VARCHAR(100),
        Start_Date DATE,
        End_Date DATE
    );
""")

# Data insert karo
for _, row in df.iterrows():
    cur.execute("""
        INSERT INTO EVDATA (Car_ID, Car_Name, Model, Rent_Per_Day, Availability, Customer_Name, Start_Date, End_Date)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
        ON CONFLICT (Car_ID) DO NOTHING;
    """, tuple(row))

conn.commit()
cur.close()
conn.close()

print("✅ Data inserted successfully!")
