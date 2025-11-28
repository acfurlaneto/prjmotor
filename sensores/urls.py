from django.urls import path
from sensores.views import (
    MotorListView, MotorCreateView, MotorUpdateView, MotorDeleteView,SensorListView,
    SensorCreateView, SensorUpdateView, SensorDeleteView, SensorMotorListView, SensorMotorCreateView,
    SensorMotorUpdateView, SensorMotorDeleteView, DadosSensorListView, DadosSensorCreateView,
    DadosSensorUpdateView, DadosSensorDeleteView, dashboard, home  )

urlpatterns = [
    # Home URL
    path('home/', home, name='home'),
    # Motor URLs
    path('motor/', MotorListView.as_view(), name='motor_list'),
    path('motor/create/', MotorCreateView.as_view(), name='motor_create'),
    path('motor/<int:pk>/update/', MotorUpdateView.as_view(), name='motor_update'),
    path('motor/<int:pk>/delete/', MotorDeleteView.as_view(), name='motor_delete'),
    # Sensor URLs
    path('sensor/', SensorListView.as_view(), name='sensor_list'),
    path('sensor/create/', SensorCreateView.as_view(), name='sensor_create'),
    path('sensor/<int:pk>/update/', SensorUpdateView.as_view(), name='sensor_update'),
    path('sensor/<int:pk>/delete/', SensorDeleteView.as_view(), name='sensor_delete'),
    # SensorMotor URLs
    path('sensormotor/', SensorMotorListView.as_view(), name='sensormotor_list'),
    path('sensormotor/create/', SensorMotorCreateView.as_view(), name='sensormotor_create'),
    path('sensormotor/<int:pk>/update/', SensorMotorUpdateView.as_view(), name='sensormotor_update'),
    path('sensormotor/<int:pk>/delete/', SensorMotorDeleteView.as_view(), name='sensormotor_delete'),
    # DadosSensor URLs
    path('dadossensores/', DadosSensorListView.as_view(), name='dadossensor_list'),
    path('dadossensores/create/', DadosSensorCreateView.as_view(), name='dadossensor_create'),
    path('dadossensores/<int:pk>/update/', DadosSensorUpdateView.as_view(), name='dadossensor_update'),
    path('dadossensores/<int:pk>/delete/', DadosSensorDeleteView.as_view(), name='dadossensor_delete'),
        # Dashboard URL
    path('', dashboard, name='dashboard'),
]
