import streamlit as st
import pandas as pd
import joblib
model = joblib.load("models/best_model.pkl")

model_columns = joblib.load("models/model_columns.pkl")

st.title("House Price Prediction App")

st.write(
    "Enter the details of a house below to predict its estimated sale price."
)
overall_qual = st.number_input(
    "Overall House Quality (1–10)",
    min_value=1,
    max_value=10,
    value=5
)
gr_liv_area = st.number_input(
    "Above Ground Living Area (sq ft)",
    min_value=100,
    value=1500
)
second_floor = st.number_input(
    "Second Floor Area (sq ft)",
    min_value=0,
    value=0
)

total_bsmt = st.number_input(
    "Total Basement Area (sq ft)",
    min_value=0,
    value=800
)

bsmt_fin_sf1 = st.number_input(
    "Finished Basement Area (sq ft)",
    min_value=0,
    value=500
)

first_floor = st.number_input(
    "First Floor Area (sq ft)",
    min_value=0,
    value=800
)

lot_area = st.number_input(
    "Lot Area (sq ft)",
    min_value=100,
    value=8000
)

garage_area = st.number_input(
    "Garage Area (sq ft)",
    min_value=0,
    value=400
)

garage_cars = st.number_input(
    "Garage Capacity (Cars)",
    min_value=0,
    max_value=5,
    value=2
)

year_built = st.number_input(
    "Year Built",
    min_value=1800,
    max_value=2026,
    value=2000
)

neighborhood = st.selectbox(
    "Neighborhood",
    [
        "Blmngtn", "Blueste", "BrDale", "BrkSide",
        "ClearCr", "CollgCr", "Crawfor", "Edwards",
        "Gilbert", "IDOTRR", "MeadowV", "Mitchel",
        "NAmes", "NPkVill", "NWAmes", "NoRidge",
        "NridgHt", "OldTown", "SWISU", "Sawyer",
        "SawyerW", "Somerst", "StoneBr", "Timber",
        "Veenker"
    ]
)

house_style = st.selectbox(
    "House Style",
    [
        "1.5Fin", "1.5Unf", "1Story", "2.5Fin",
        "2.5Unf", "2Story", "SFoyer", "SLvl"
    ]
)

exter_qual = st.selectbox(
    "Exterior Quality",
    ["Ex", "Fa", "Gd", "TA"]
)

kitchen_qual = st.selectbox(
    "Kitchen Quality",
    ["Ex", "Fa", "Gd", "TA"]
)

garage_type = st.selectbox(
    "Garage Type",
    ["2Types", "Attchd", "Basment", "BuiltIn",
     "CarPort", "Detchd", "None"]
)

input_data = pd.DataFrame(0, index=[0], columns=model_columns)

input_data["OverallQual"] = overall_qual
input_data["GrLivArea"] = gr_liv_area
input_data["2ndFlrSF"] = second_floor
input_data["TotalBsmtSF"] = total_bsmt
input_data["BsmtFinSF1"] = bsmt_fin_sf1
input_data["1stFlrSF"] = first_floor
input_data["LotArea"] = lot_area
input_data["GarageArea"] = garage_area
input_data["GarageCars"] = garage_cars
input_data["YearBuilt"] = year_built

categorical_inputs = {
    "Neighborhood": neighborhood,
    "HouseStyle": house_style,
    "ExterQual": exter_qual,
    "KitchenQual": kitchen_qual,
    "GarageType": garage_type
}

for feature, category in categorical_inputs.items():
    column_name = f"{feature}_{category}"

    if column_name in model_columns:
        input_data[column_name] = 1

if st.button("Predict House Price"):
    st.write(
    input_data.loc[:, input_data.iloc[0] != 0]
)
    prediction = model.predict(input_data)

    st.success(
        f"Estimated House Price: ${prediction[0]:,.2f}"
    )