# scripts/generate_fake_data.py
import pandas as pd
import numpy as np
from faker import Faker
import random
import os

fake = Faker()

# Ensure data folder exists
os.makedirs('data/raw', exist_ok=True)

# -------------------------------
# Generate Shipments Data
# -------------------------------
num_shipments = 500
shipments = []

for i in range(1, num_shipments + 1):
    shipment_date = fake.date_between(start_date='-1y', end_date='today')
    delivery_delay = random.randint(0, 7)  # up to 7 days
    delivery_date = shipment_date + pd.Timedelta(days=delivery_delay)
    status = random.choices(['Delivered', 'In-Transit', 'Delayed'], weights=[0.7,0.2,0.1])[0]
    
    shipments.append({
        'ShipmentID': f'SHP{i:04d}',
        'OriginCity': fake.city(),
        'DestinationCity': fake.city(),
        'ShipmentDate': shipment_date,
        'DeliveryDate': delivery_date,
        'Weight_kg': round(random.uniform(100, 2000), 2),
        'ShippingCost_USD': round(random.uniform(50, 5000), 2),
        'Status': status
    })

df_shipments = pd.DataFrame(shipments)
df_shipments.to_csv('data/raw/shipments.csv', index=False)

# -------------------------------
# Generate Vehicles Data
# -------------------------------
num_vehicles = 50
vehicle_types = ['Truck', 'Van', 'Cargo']
vehicles = []

for i in range(1, num_vehicles + 1):
    vehicles.append({
        'VehicleID': f'VEH{i:03d}',
        'VehicleType': random.choice(vehicle_types),
        'Capacity_kg': round(random.uniform(1000, 5000), 2),
        'FleetStatus': random.choices(['Active', 'Maintenance'], weights=[0.8,0.2])[0]
    })

df_vehicles = pd.DataFrame(vehicles)
df_vehicles.to_csv('data/raw/vehicles.csv', index=False)

# -------------------------------
# Generate Drivers Data
# -------------------------------
num_drivers = 50
drivers = []

for i in range(1, num_drivers + 1):
    drivers.append({
        'DriverID': f'DRV{i:03d}',
        'Name': fake.name(),
        'LicenseType': random.choice(['A', 'B', 'C']),
        'AssignedVehicleID': f'VEH{random.randint(1,num_vehicles):03d}'
    })

df_drivers = pd.DataFrame(drivers)
df_drivers.to_csv('data/raw/drivers.csv', index=False)

print("✅ Fake raw data generated and saved in data/raw/")