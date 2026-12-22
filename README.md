# Vehicle CO₂ Emission Prediction

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Polynomial_Regression-Model-6C63FF?style=flat-square" alt="Polynomial Regression">
  <img src="https://img.shields.io/badge/Scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" alt="Scikit-learn">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit">
</p>


A regression-based project that estimates vehicle carbon dioxide emissions from engine and fuel-consumption characteristics. A trained scikit-learn pipeline is used by a Streamlit application to generate interactive predictions.

## Problem statement

Vehicle emissions vary with engine configuration and fuel consumption. This project explores a polynomial regression approach to model the relationship between selected vehicle characteristics and CO₂ emissions.

## Dataset and features

The project documentation identifies the Fuel Consumption and CO₂ Emissions dataset for Canada (Kaggle source).

| Feature | Description |
|---|---|
| `ENGINESIZE` | Engine size in litres |
| `CYLINDERS` | Number of engine cylinders |
| `FUELCONSUMPTION_COMB` | Combined fuel consumption in L/100 km |

Target: `CO2EMISSIONS`, measured in grams per kilometre (g/km).

## Methodology

- Explore the relationship between vehicle specifications and emissions.
- Handle outliers using the project's IQR-based approach.
- Generate polynomial features to model non-linear relationships.
- Use a scikit-learn pipeline for preprocessing and regression.
- Evaluate with R² and RMSE.
- Serialize the fitted pipeline as `co2_pipeline.pkl` for application use.

## Reported evaluation

The existing project evaluation reports:

| Metric | Value |
|---|---:|
| R² | 0.888 |
| RMSE | 18.77 g/km |

These are the project's reported results; re-run the original evaluation procedure to independently reproduce them before using them in formal claims. R² describes variance explained on the evaluated data, while RMSE expresses typical prediction error in the target's units.

## Streamlit application

The application accepts engine size, cylinder count, and combined fuel consumption, then displays predicted CO₂ emissions in g/km.

A hosted application link is listed in the original project documentation: [Open Streamlit app](https://co2emissionprediction-app.streamlit.app/).

Run locally:

```bash
git clone https://github.com/Janisha2005/CO2_Emission_Prediction.git
cd CO2_Emission_Prediction
python -m venv .venv
# Activate the environment, then:
pip install -r requirements.txt
streamlit run app.py
```

The app loads `co2_pipeline.pkl` from the project directory. The trained pipeline is included in this repository.

## Technology

Python, Pandas, NumPy, Scikit-learn, Joblib, and Streamlit.

## Limitations

- The model uses only three input features; it does not account for every factor affecting real-world emissions.
- Predictions reflect patterns in the source dataset and may not generalise to all vehicle types, driving conditions, or newer vehicle technologies.
- The reported metrics should be interpreted in the context of the original evaluation split and preprocessing.
- This is an educational prediction application, not an official emissions certification or regulatory measurement.

## Author

Janisha S · [GitHub](https://github.com/Janisha2005) · [LinkedIn](https://www.linkedin.com/in/s-janisha) · [Portfolio](https://janisha2005.github.io/Janisha-S-Portfolio/)
