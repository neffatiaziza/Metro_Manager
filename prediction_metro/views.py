from django.shortcuts import render

# Create your views here.



from django.shortcuts import render
from .forms import PredictionForm
import joblib
import os
import numpy as np

# Charger le modèle et le scaler
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model.pkl')
SCALER_PATH = os.path.join(os.path.dirname(__file__), 'scaler.pkl')

# Charger les objets enregistrés
model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)

def predict(request):
    prediction = None
    if request.method == 'POST':
        form = PredictionForm(request.POST)
        if form.is_valid():
           Usage_Hours = form.cleaned_data['Usage_Hours']
           Temperature = form.cleaned_data['Temperature']
           Vibration_Level = form.cleaned_data['Vibration_Level']
           Equipement_ID=0
           Voltage_Fluctuation = form.cleaned_data['Voltage_Fluctuation']
           Load_Percentage = form.cleaned_data['Load_Percentage']
            # Ajouter d'autres features si nécessaire
            
            # Créer un tableau de features pour le modèle
             # Ajoutez selon votre modèle
           features = np.array([[0,Usage_Hours, Temperature, Vibration_Level,Voltage_Fluctuation,Load_Percentage]])


            # Appliquer la même normalisation/standardisation que lors de l'entraînement
           features_scaled = scaler.transform(features)  # Applique la transformation
           features_scaled_for_model = features_scaled[:, 1:]
            # Faire la prédiction
           prediction = model.predict(features_scaled_for_model)[0]

    else:
        form = PredictionForm()

    
    test_features = np.array([[0, 1226, 30, 0.6, 2.5, 83]])
    test_scaled = scaler.transform(test_features)
    test_scaled_for_model = test_scaled[:, 1:]
    test_prediction = model.predict(test_scaled_for_model)[0]
    print("Test prédiction :", test_prediction)

    return render(request, 'admin/prediction_form.html', {'form': form, 'prediction': prediction})
