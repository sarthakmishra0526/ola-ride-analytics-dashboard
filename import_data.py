import pandas as pd
import mysql.connector
from sqlalchemy import create_engine

# Load dataset
df = pd.read_csv("data/ola_rides_cleaned.csv")

# MySQL connection
from sqlalchemy import create_engine

engine = create_engine(
"mysql+mysqlconnector://root:Sarthak123@localhost:3306/ola_analytics"
)

# Insert dataframe into MySQL
df.to_sql(
    name="ola_rides",
    con=engine,
    if_exists="append",
    index=False
)

print("✅ Data Imported Successfully!")