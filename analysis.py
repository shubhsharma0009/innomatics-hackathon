
import pandas as pd
import json
import sqlite3

# load orders file
orders = pd.read_csv("orders.csv")

# load users file
with open("users.json", "r") as f:
    users_raw = json.load(f)
users_df = pd.DataFrame(users_raw)

# load restaurant db
conn = sqlite3.connect("restaurants.db")
query = "SELECT * FROM restaurants"
restaurants = pd.read_sql(query, conn)

# merge all data
temp = orders.merge(users_df, on="user_id", how="left")
final_df = temp.merge(restaurants, on="restaurant_id", how="left")

# save final file
final_df.to_csv("final_food_delivery_dataset.csv", index=False)
print("Final dataset created successfully!")
