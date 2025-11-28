from django import forms
from .models import Motor, Sensor, SensorMotor, DadosSensor

class MotorForm(forms.ModelForm):
    class Meta:
        model = Motor
        fields = ['Marca', 'Modelo', 'Potencia', 'Descricao']
        labels = {
            'Marca': 'Marca do Motor',
            'Modelo': 'Modelo do Motor',
            'Potencia': 'Potência do Motor (em HP)',
            'Descricao': 'Descrição do Motor',
        }
    
class SensorForm(forms.ModelForm):
    class Meta:
        model = Sensor
        fields = ['Nome', 'Tipo']
        labels = {
            'Nome': 'Nome do Sensor',
            'Tipo': 'Tipo do Sensor',
        }

class SensorMotorForm(forms.ModelForm):
    class Meta:
        model = SensorMotor
        fields = ['MotorId', 'SensorId']
        labels = {
            'MotorId': 'Motor',
            'SensorId': 'Sensor',
        }

class DadosSensorForm(forms.ModelForm):
    class Meta:
        model = DadosSensor
        fields = ['MotorId', 'SensorId', 'Valor']
        labels = {
            'MotorId': 'Motor',
            'SensorId': 'Sensor',
            'Valor': 'Valor do Sensor',
        }