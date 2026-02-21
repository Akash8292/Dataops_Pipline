import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("postgresql://user:password@postgres:5432/dataops")

df = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv")

df.to_sql("raw_iris", engine, if_exists="replace", index=False)

print("Data ingested successfully")