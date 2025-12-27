from flask import Flask, render_template, request
import pandas as pd
import pickle

# 1️⃣ First, define the app
app = Flask(__name__)

# 2️⃣ Load model
model = pickle.load(open("model/car_price_model.pkl", "rb"))

trained_columns = [
    "Age","kmDriven","Owner","AskPrice",
    "Brand_BMW","Brand_Chevrolet","Brand_Ford","Brand_Honda","Brand_Hyundai",
    "Brand_Jeep","Brand_Kia","Brand_MG","Brand_Mahindra","Brand_Maruti Suzuki",
    "Brand_Mercedes-Benz","Brand_Nissan","Brand_Other","Brand_Renault",
    "Brand_Skoda","Brand_Tata","Brand_Toyota","Brand_Volkswagen",
    "Transmission_Manual","FuelType_Hybrid/CNG","FuelType_Petrol",

    "model_1 Series","model_1000","model_2.8 Legender 4X2","model_3 DOOR",
    "model_3 Series","model_3 Series GT","model_3 Series Gran Limousine",
    "model_5 Series","model_5 Series Gt","model_7 Series","model_800",

    "model_A Class","model_A-Star","model_A3","model_A4","model_A5","model_A6",
    "model_A8 L","model_ASTOR","model_Accent","model_Accent Hatchback",
    "model_Accord","model_Alcazar","model_Alto","model_Alto 800",
    "model_Alto K10","model_Alto-800","model_Alto-K10","model_Altroz",
    "model_Alturas G4","model_Amaze","model_Ambassador","model_Ameo",
    "model_Aspire","model_Aura","model_Avventura",

    "model_B Class","model_BRV","model_Baleno","model_Baleno-RS","model_Beat",
    "model_Beetle","model_Bolero","model_Bolero Neo","model_Bolero Neo Plus",
    "model_Bolero Power Plus","model_Bolt","model_Brezza","model_Brio",

    "model_C Class","model_C-Class","model_CERATO","model_CLA","model_CLS-Class",
    "model_CR-V","model_CRV","model_Camry","model_Captur","model_Carens",
    "model_Carnival","model_Cayenne","model_Cedia","model_Celerio",
    "model_Celerio X","model_Celerio-X","model_Ciaz","model_City",
    "model_City Hybrid eHEV","model_City ZX","model_Civic","model_Compass",
    "model_Cooper","model_Cooper 3 DOOR","model_Cooper 5 DOOR",
    "model_Cooper Convertible","model_Cooper Countryman","model_Cooper S",
    "model_Corolla","model_Corolla Altis","model_Corsa","model_Countryman",
    "model_Creta","model_Creta Facelift","model_CrossPolo","model_Cruze",

    "model_D-Max V-Cross","model_Discovery","model_Discovery Sport",
    "model_Duster","model_Dzire",

    "model_E-20","model_E-Class","model_EON","model_Ecosport","model_Eeco",
    "model_Elantra","model_Elevate","model_Elite i20","model_Endeavour",
    "model_Enjoy","model_Eon","model_Ertiga","model_Esteem","model_Estilo",
    "model_Estima","model_Etios","model_Etios Cross","model_Etios Liva",
    "model_Exter",

    "model_Fabia","model_Fiesta","model_Fiesta Classic","model_Figo",
    "model_Figo Aspire","model_Fluence","model_Fluidic Verna","model_Fortuner",
    "model_Free Style","model_Freelander 2","model_Fronx",

    "model_GL-Class","model_GLA","model_GLA Class","model_GLE","model_GLE Class",
    "model_GLS","model_GO","model_GO Plus","model_GTI","model_Getz",
    "model_Getz Prime","model_Glanza","model_Grand Punto","model_Grand Vitara",
    "model_Grand i10","model_Grand i10 Nios","model_Grand i10 Prime",
    "model_Gypsy",

    "model_Harrier","model_Hector","model_Hector Plus","model_Hexa",

    "model_i10","model_i20","model_i20 Active","model_i20 N Line",

    "model_Swift","model_Swift Dzire","model_Swift-Dzire",
    "model_Swift-Dzire-Tour",

    "model_Thar","model_Tiago","model_Tigor","model_Tiguan","model_Triber",

    "model_Wagon R","model_Wagon R 1.0","model_Wagon-R",
    "model_Wagon-R-1-0","model_Wagon-R-Stingray",

    "model_X1","model_X3","model_X5","model_XUV300","model_XUV500","model_XUV700",

    "model_Zen Estilo","model_Zen-Estilo","model_Zest"
]

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    error = None

    if request.method == "POST":
        try:
            # Get inputs
            brand = request.form.get("brand").strip()
            model_name = request.form.get("model").strip()
            age = int(request.form.get("age"))
            km = int(request.form.get("km"))
            transmission = request.form.get("transmission")
            owner = request.form.get("owner")
            fuel = request.form.get("fuel")

            # Validate owner
            owner_map = {"First Owner": 0, "Second Owner": 1, "Third Owner": 2}
            if owner not in owner_map:
                error = "Invalid owner type."
                return render_template("index.html", prediction=prediction, error=error)
            owner = owner_map[owner]

            # Handle unknown brands
            known_brands = [c.replace("Brand_", "") for c in trained_columns if c.startswith("Brand_")]
            if brand not in known_brands:
                brand = "Other"

            # Build input dataframe
            input_df = pd.DataFrame(0, index=[0], columns=trained_columns)
            input_df["Age"] = age
            input_df["kmDriven"] = km
            input_df["Owner"] = owner

            # One-hot encoding
            for col_name, val in [
                (f"Brand_{brand}", 1),
                (f"model_{model_name}", 1),
                (f"Transmission_{transmission}", 1),
                (f"FuelType_{fuel}", 1)
            ]:
                if col_name in input_df.columns:
                    input_df[col_name] = val
                else:
                    error = "Entered car details are ambiguous or unseen. Please enter valid data."
                    return render_template("index.html", prediction=prediction, error=error)

            # Predict
            prediction = float(model.predict(input_df)[0])

        except ValueError:
            error = "Please enter valid numeric values."
        except Exception as e:
            error = f"Something went wrong: {e}"

    return render_template("index.html", prediction=prediction, error=error)

if __name__ == "__main__":
    app.run(debug=True)