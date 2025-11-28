from django.shortcuts import render
from django.views.generic import ListView,  CreateView, UpdateView, DeleteView
from sensores.models import Motor, Sensor, SensorMotor, DadosSensor
from sensores.form import MotorForm, SensorForm, SensorMotorForm, DadosSensorForm
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
# Create your views here.

def home(request):
    return render(request, 'home.html')

def dashboard(request):
    total_motors = Motor.objects.count()
    total_sensors = Sensor.objects.count()
    total_sensor_motors = SensorMotor.objects.count()
    ultimos_dados = DadosSensor.objects.order_by('-DataHora')[:10]
    context = {
        'total_motors': total_motors,
        'total_sensors': total_sensors,
        'total_sensor_motors': total_sensor_motors,
        'ultimos_dados': ultimos_dados,
    }
    return render(request, 'dashboard.html', context)

class MotorListView(LoginRequiredMixin, ListView):
    model = Motor
    template_name = 'motor_list.html'

class MotorCreateView(LoginRequiredMixin, CreateView):
    model = Motor
    form_class = MotorForm
    template_name = 'motor_form.html'
    success_url = reverse_lazy('motor_list')

class MotorUpdateView(LoginRequiredMixin, UpdateView):
    model = Motor
    form_class = MotorForm
    template_name = 'motor_form.html'
    success_url = reverse_lazy('motor_list')

class MotorDeleteView(LoginRequiredMixin, DeleteView):
    model = Motor
    template_name = 'motor_confirm_delete.html'
    success_url = reverse_lazy('motor_list')

class SensorListView(LoginRequiredMixin, ListView):
    model = Sensor
    template_name = 'sensor_list.html'

class SensorCreateView(LoginRequiredMixin, CreateView):
    model = Sensor
    form_class = SensorForm
    template_name = 'sensor_form.html'
    success_url = reverse_lazy('sensor_list')

class SensorUpdateView(LoginRequiredMixin, UpdateView):
    model = Sensor
    form_class = SensorForm
    template_name = 'sensor_form.html'
    success_url = reverse_lazy('sensor_list')

class SensorDeleteView(LoginRequiredMixin, DeleteView):
    model = Sensor
    template_name = 'sensor_confirm_delete.html'
    success_url = reverse_lazy('sensor_list')

class SensorMotorListView(LoginRequiredMixin, ListView):
    model = SensorMotor
    template_name = 'sensormotor_list.html'

class SensorMotorCreateView(LoginRequiredMixin, CreateView):
    model = SensorMotor
    form_class = SensorMotorForm
    template_name = 'sensormotor_form.html'
    success_url = reverse_lazy('sensormotor_list')

class SensorMotorUpdateView(LoginRequiredMixin, UpdateView):
    model = SensorMotor
    form_class = SensorMotorForm
    template_name = 'sensormotor_form.html'
    success_url = reverse_lazy('sensormotor_list')

class SensorMotorDeleteView(LoginRequiredMixin, DeleteView):
    model = SensorMotor
    template_name = 'sensormotor_confirm_delete.html'
    success_url = reverse_lazy('sensormotor_list')

class DadosSensorListView(LoginRequiredMixin, ListView):
    model = DadosSensor
    template_name = 'dadossensor_list.html'

class DadosSensorCreateView(LoginRequiredMixin, CreateView):
    model = DadosSensor
    form_class = DadosSensorForm
    template_name = 'dadossensor_form.html'
    success_url = reverse_lazy('dadossensor_list')

class DadosSensorUpdateView(LoginRequiredMixin, UpdateView):
    model = DadosSensor
    form_class = DadosSensorForm
    template_name = 'dadossensor_form.html'
    success_url = reverse_lazy('dadossensor_list')

class DadosSensorDeleteView(LoginRequiredMixin, DeleteView):
    model = DadosSensor
    template_name = 'dadossensor_confirm_delete.html'
    success_url = reverse_lazy('dadossensor_list')
    
