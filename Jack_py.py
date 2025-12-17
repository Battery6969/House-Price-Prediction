# Simple linear regression on house prices

import pandas as pd
import numpy as np
import streamlit as st
from sklearn.linear_model import LinearRegression

Area = []
Bedrooms = []
Bathrooms = []
Floors = []
Year = []
Location = []
Condition = []
Garage = []
Price = []

#Changing text input to numerical values so we can use it.
df = pd.read_csv("Bengaluru_Realistic_25L_to_10Cr.csv")

for A in df['Area']:
    Area.append(int(A))

for bed in df['Bedrooms']:
    Bedrooms.append(int(bed))

for bath in df['Bathrooms']:
    Bathrooms.append(int(bath))

for floor in df['Floors']:
    Floors.append(int(floor))

for year in df['YearBuilt']:
    Year.append(int(year))

for loc in df['Location']:
    if loc == 'Downtown':
        Location.append(3)
    elif loc == 'Urban':
        Location.append(2)
    elif loc == 'Suburban':
        Location.append(1)
    else:
        Location.append(0)

for cond in df['Condition']:
    if cond == 'Excellent':
        Condition.append(3)
    elif cond == 'Good':
        Condition.append(2)
    elif cond == 'Fair':
        Condition.append(1)
    else:
        Condition.append(0)

for garage in df['Garage']:
    Garage.append(1 if garage == 'Yes' else 0)

for price in df['Price']:
    Price.append(int(price))
x = np.column_stack((Area,Bedrooms,Bathrooms,Floors,Year,Location,Condition,Garage))
y = np.array(Price)
model = LinearRegression()
model.fit(x, y)

#Streamlit part
st.title("House price prediction")
st.write("predicts house prices using Multiple Linear Regression")
Bedrooms_count = st.slider("Number of Bedrooms?", 1, 10)
Bathrooms_count = st.slider("Number of Bathrooms?", 1, 10)
Area_size = st.slider("Area in square feet?", 300, 10000, step=10)
Floors_count = st.slider("Number of Floors?", 1, 5)
Year_built = st.slider("Year Built?", 1980, 2024)
Location_option = st.selectbox("Location", ("Downtown", "Urban", "Suburban", "Rural"))
Condition_option = st.selectbox("Condition", ("Excellent", "Good", "Fair", "Poor"))
Garage_option = st.selectbox("Garage", ("Yes", "No"))

if st.button("Predict Price"):

    garage_value = 1 if Garage_option == "Yes" else 0

    if Location_option == "Downtown":
        location_value = 3
    elif Location_option == "Urban":
        location_value = 2
    elif Location_option == "Suburban":
        location_value = 1
    else:
        location_value = 0

    if Condition_option == "Excellent":
        condition_value = 3
    elif Condition_option == "Good":
        condition_value = 2
    elif Condition_option == "Fair":
        condition_value = 1
    else:
        condition_value = 0
    predicted_price = model.predict([[int(Area_size),int(Bedrooms_count),int(Bathrooms_count),int(Floors_count),int(Year_built),int(location_value),int(condition_value),int(garage_value)]])
    st.success(f"House price is {predicted_price[0]:.0f}")