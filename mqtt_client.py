import paho.mqtt.client as mqtt
import os
import sys
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "setup.settings")
import django
django.setup()

    # Models
from sensores.models import MensagemMQTT, DadosSensor, Motor, Sensor

    # MQTT CONFIG
BROKER = "leopard.lmq.cloudamqp.com"
PORT = 1883
TOPIC = "dadosSensor"

USERNAME = "idoufayf:idoufayf"
PASSWORD = "DpH2tqSXK2l4s3tx5DNr3_ppS9aYGTis"


def on_connect(client, userdata, flags, reason_code, properties):
    print("Conectado ao broker! Código:", reason_code)
    client.subscribe(TOPIC)


def on_message(client, userdata, message):
    import json

    data = json.loads(message.payload.decode())
    print("Mensagem recebida:", data)

    valor = data["valor"]
    motor_id = data["motorid"]
    sensor_id = data["sensorid"]

        # --- Verifica Motor ---
    try:
        motor = Motor.objects.get(id=motor_id)
    except Motor.DoesNotExist:
        print(f"❌ ERRO: Motor com id {motor_id} não existe!")
        return

        # --- Verifica Sensor ---
    try:
        sensor = Sensor.objects.get(id=sensor_id)
    except Sensor.DoesNotExist:
        print(f"❌ ERRO: Sensor com id {sensor_id} não existe!")
        return

        # --- Salva os dados ---
    DadosSensor.objects.create(
        Valor=float(valor),
         MotorId=motor,   # <--- CORRETO
         SensorId=sensor  # <--- CORRETO
     )
    print(f"✔️ Salvo no banco: Motor {motor_id}, Sensor {sensor_id}, Valor {valor}")

    MensagemMQTT.objects.create(
        topico=message.topic,
        mensagem=data
    )

    print("✔️ Mensagem salva no banco Django:", data)
        # --- Salva mensagem bruta ---
    MensagemMQTT.objects.create(
        topico=message.topic,
        mensagem=data
    )

    print("✔️ Mensagem salva no banco Django:", data)

        # Salva em MensagemMQTT (agora com os nomes corretos)
    MensagemMQTT.objects.create(
        topico=message.topic,
        mensagem=data
    )

    print("Mensagem bruta salva em MensagemMQTT:", data)


    # Configura MQTT
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set(USERNAME, PASSWORD)

client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT)
client.loop_forever()