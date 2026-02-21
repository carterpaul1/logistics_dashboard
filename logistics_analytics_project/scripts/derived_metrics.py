# scripts/derived_metrics.py
import pandas as pd
import os

# Ensure cleaned folder exists
os.makedirs('data/cleaned', exist_ok=True)

# Load cleaned shipments
df_shipments = pd.read_csv('data/cleaned/shipments_cleaned.csv')

# Convert dates
df_shipments['ShipmentDate'] = pd.to_datetime(df_shipments['ShipmentDate'])
df_shipments['DeliveryDate'] = pd.to_datetime(df_shipments['DeliveryDate'])

# -------------------------------
# Derived Metrics
# -------------------------------
# Delivery time in days
df_shipments['DeliveryTimeDays'] = (df_shipments['DeliveryDate'] - df_shipments['ShipmentDate']).dt.days

# Cost per kg
df_shipments['CostPerKg'] = df_shipments['ShippingCost_USD'] / df_shipments['Weight_kg']

# Calculate delivery time in days
df_shipments['DeliveryTimeDays'] = (df_shipments['DeliveryDate'] - df_shipments['ShipmentDate']).dt.days

# On-time delivery flag based on SLA (<=7 days)
df_shipments['OnTimeDelivery'] = df_shipments.apply(
    lambda row: 1 if (row['Status'] == 'Delivered' and row['DeliveryTimeDays'] <= 7) else 0,
    axis=1
)

# Save with derived metrics
df_shipments.to_csv('data/cleaned/shipments_cleaned_metrics.csv', index=False)

print("✅ Derived metrics added and saved in data/cleaned/shipments_cleaned_metrics.csv")