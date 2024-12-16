from django import forms

class PredictionForm(forms.Form):
    Usage_Hours = forms.FloatField(label="Usage_Hours")
    Temperature = forms.FloatField(label="Temperature")
    Vibration_Level = forms.FloatField(label="Vibration_Level")
    Voltage_Fluctuation = forms.FloatField(label="Voltage_Fluctuation")
    Load_Percentage = forms.FloatField(label="Load_Percentage")

