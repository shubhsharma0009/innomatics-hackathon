import pandas as pd

# loading the file once
df = pd.read_csv("final_food_delivery_dataset.csv")

# Q1 - total orders by gold members
gold_only = df[df["membership"] == "Gold"]
gold_orders = len(gold_only)
print("Q1: Total Orders by Gold Members")
print("Gold Orders:", gold_orders)

# Q2 - total revenue from Hyderabad
hyd = df[df["city"] == "Hyderabad"]
hyd_revenue = hyd["total_amount"].sum()
print("\nQ2: Total Revenue from Hyderabad")
print("Revenue (Rounded):", round(hyd_revenue))

# Q3 - distinct users
unique_users = df["user_id"].nunique()
print("\nQ3: Total Distinct Users")
print("Distinct Users:", unique_users)

# Q4 - average order value for gold members
avg_gold_order = gold_only["total_amount"].mean()
print("\nQ4: Average Order Value for Gold Members")
print("Average Order Value:", round(avg_gold_order, 2))

# Q5 - orders with rating >= 4.5
high_rating = df[df["rating"] >= 4.5]
print("\nQ5: Orders with Rating >= 4.5")
print("Total Orders:", len(high_rating))

# Q6 - gold orders in Chennai
gold_chennai = df[(df["membership"] == "Gold") & (df["city"] == "Chennai")]
print("\nQ17: Gold Orders in Top Revenue City (Chennai)")
print("Total Orders:", len(gold_chennai))

# Q7 - total rows in dataset
print("\nQ18: Total Rows in Final Merged Dataset")
print("Total Rows:", len(df))
