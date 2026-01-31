import pandas as pd

# load dataset
df = pd.read_csv("final_food_delivery_dataset.csv")

print("\nAll columns:")
print(df.columns.tolist())

# show column names (run once to check)
print("Columns in dataset:")
print(df.columns)


# -----------------------
# Q1: gold revenue by city
# -----------------------
gold = df[df["membership"] == "Gold"]
gold_city_rev = gold.groupby("city")["total_amount"].sum()
print("\nQ1: Gold Revenue by City")
print(gold_city_rev)


# -----------------------
# Q2: avg order by cuisine
# -----------------------
avg_cuisine = df.groupby("cuisine")["total_amount"].mean()
print("\nQ2: Average Order Value by Cuisine")
print(avg_cuisine)



# ques 3
user_total = df.groupby("user_id")["total_amount"].sum()
high_spenders = user_total[user_total > 1000]
print("\nQ3: Users with total spending > 1000")
print("Count:", len(high_spenders))

# ques 4
bins = [3.0, 3.5, 4.0, 4.5, 5.0]
labels = ["3.0-3.5", "3.6-4.0", "4.1-4.5", "4.6-5.0"]
df["rating_range"] = pd.cut(df["rating"], bins=bins, labels=labels, include_lowest=True)
rating_revenue = df.groupby("rating_range")["total_amount"].sum()
print("\nQ4: Revenue by Rating Range")
print(rating_revenue)


# ques 5
gold_df = df[df["membership"] == "Gold"]
avg_city_gold = gold_df.groupby("city")["total_amount"].mean()
print("\nQ5: Avg Order Value by City (Gold Members)")
print(avg_city_gold.sort_values(ascending=False))

# ques 6
cuisine_stats = df.groupby("cuisine").agg(
    restaurant_count=("restaurant_name_y", "nunique"),
    total_revenue=("total_amount", "sum")
)
print("\nQ6: Cuisine Stats (Restaurant Count + Revenue)")
print(cuisine_stats.sort_values("restaurant_count"))

# ques 7
total_orders = len(df)
gold_orders = len(df[df["membership"] == "Gold"])
percentage = (gold_orders / total_orders) * 100
print("\nQ7: Percentage of Orders by Gold Members")
print("Percentage:", round(percentage), "%")


# Q8: high avg order (<20 orders)
order_count = df.groupby("restaurant_name_y")["order_id"].count()
avg_order = df.groupby("restaurant_name_y")["total_amount"].mean()
less_20 = order_count[order_count < 20].index
filtered_avg = avg_order[avg_order.index.isin(less_20)]
print("\nQ8: Restaurants with <20 orders (Highest Avg Order)")
print(filtered_avg.sort_values(ascending=False))

print("\nDetails of Restaurant_294:")
print(df[df["restaurant_name_y"] == "Restaurant_294"][["restaurant_name_y", "name"]].head())

print("\nCheck restaurant_name_x for Restaurant_294:")
print(df[df["restaurant_name_y"] == "Restaurant_294"]["restaurant_name_x"].head())


 
# ques 9
combo_revenue = df.groupby(["membership", "cuisine"])["total_amount"].sum()
print("\nQ9: Revenue by Membership + Cuisine")
print(combo_revenue.sort_values(ascending=False))


# ques 10
df["order_date"] = pd.to_datetime(df["order_date"])
df["quarter"] = df["order_date"].dt.quarter
quarter_revenue = df.groupby("quarter")["total_amount"].sum()
print("\nQ10: Revenue by Quarter")
print(quarter_revenue)