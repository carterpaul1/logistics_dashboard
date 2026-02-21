# scripts/clean_validate_data.py
import pandas as pd
import os

# Ensure cleaned folder exists
os.makedirs('data/cleaned', exist_ok=True)

# -------------------------------
# Clean Shipments Data
# -------------------------------
df_shipments = pd.read_csv('data/raw/shipments.csv')

# Convert dates
df_shipments['ShipmentDate'] = pd.to_datetime(df_shipments['ShipmentDate'])
df_shipments['DeliveryDate'] = pd.to_datetime(df_shipments['DeliveryDate'])

# Remove invalid rows
df_shipments = df_shipments[df_shipments['Weight_kg'] > 0]
df_shipments = df_shipments[df_shipments['ShippingCost_USD'] > 0]
df_shipments = df_shipments[df_shipments['DeliveryDate'] >= df_shipments['ShipmentDate']]

# Remove duplicates
df_shipments = df_shipments.drop_duplicates(subset=['ShipmentID'])

# Save cleaned CSV
df_shipments.to_csv('data/cleaned/shipments_cleaned.csv', index=False)

# -------------------------------
# Clean Vehicles Data
# -------------------------------
df_vehicles = pd.read_csv('data/raw/vehicles.csv')
df_vehicles = df_vehicles[df_vehicles['Capacity_kg'] > 0]
df_vehicles = df_vehicles.drop_duplicates(subset=['VehicleID'])
df_vehicles.to_csv('data/cleaned/vehicles_cleaned.csv', index=False)

# -------------------------------
# Clean Drivers Data
# -------------------------------
df_drivers = pd.read_csv('data/raw/drivers.csv')
df_drivers = df_drivers.drop_duplicates(subset=['DriverID'])
df_drivers.to_csv('data/cleaned/drivers_cleaned.csv', index=False)

print("✅ Data cleaned and saved in data/cleaned/")