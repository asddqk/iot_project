import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Если установлен python-dotenv, подхватываем .env из корня репозитория
try:
    from dotenv import load_dotenv
    load_dotenv(ROOT / ".env")
except ImportError:
    pass

CAM_EYE_IP  = os.getenv("CAM_EYE_IP", "192.168.1.6")
CAM_ROOM_IP = os.getenv("CAM_ROOM_IP", "192.168.1.5")

CAM_EYE_STREAM   = f"http://{CAM_EYE_IP}/stream"
CAM_ROOM_CAPTURE = f"http://{CAM_ROOM_IP}/capture"

MQTT_HOST = os.getenv("MQTT_HOST", "localhost")
MQTT_PORT = int(os.getenv("MQTT_PORT", "1883"))
MQTT_USER = os.getenv("MQTT_USER", "")
MQTT_PASS = os.getenv("MQTT_PASS", "")

MODEL_PATH = os.getenv("MODEL_PATH", str(ROOT / "models" / "final_model.pt"))
