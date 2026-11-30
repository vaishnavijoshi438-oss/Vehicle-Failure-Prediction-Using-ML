import os
from pathlib import Path
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
load_dotenv()
ROOT = Path(__file__).resolve().parents[2]
url = os.getenv("DATABASE_URL", f"sqlite:///{ROOT / 'fleetguard.db'}")
engine = create_engine(url, future=True)
def init_db():
    with engine.begin() as conn:
        conn.execute(text("""CREATE TABLE IF NOT EXISTS alert_events (
            id INTEGER PRIMARY KEY,
            vehicle_id VARCHAR(40), severity VARCHAR(20), message TEXT,
            sensor_value FLOAT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )"""))
def save_alert(vehicle_id, severity, message, value):
    with engine.begin() as conn:
        conn.execute(text("INSERT INTO alert_events(vehicle_id,severity,message,sensor_value) VALUES (:v,:s,:m,:x)"),
                     {"v":vehicle_id,"s":severity,"m":message,"x":float(value)})
def read_alerts():
    with engine.connect() as conn:
        return conn.execute(text("SELECT * FROM alert_events ORDER BY id DESC LIMIT 500")).mappings().all()
