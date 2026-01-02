from fastapi import FastAPI
from datetime import datetime

app = FastAPI(
        title="aprendiendo_fast_api",
        description="Backend profesional",
        version="1.0.0")
@app.get("/")
async def root():
    """Endpoint raiz - verifica que la API esta viva"""
    return {
            "message":" Challenge Bienvenido al desafio de 60 dias",
            "day":1,
            "Status":"Iniciado",
            "timestamp": datetime.now().isoformat()}


@app.get("/progress/{day}")
async def check_progress(day:int):
    """Verifica el progreso del desafio"""
    if day > 60:
        return {
                "status":"Challenge completado",
                "celebration":"Felicitacioes eres un desarrollador python"}

    progress_percent = (day/60)*100
    if day <= 20:
        phase = "bloque 1 backend & API"
        focus = "FastAPI, async, docker"
    elif day <=40:
        phase = "bloque 2: IoT professinal"
        focus = "MQTT, microservicios, arquitectura"
    else:
        phase="bloque 3: portfolio & open source"
        focus="Proyecto final, networking"

    return {
                "day":day,
                "progress":f"{progress_percent:.1f}%",
                "phase":phase,
                "focus_areas":focus,
                "status": "En progreso"
                }

@app.get("/health")
async def healt_check():
    """Health check - para monitoreo"""
    return {
            "status":"healty",
            "service":"60-day-challenge-api",
            "uptime":"running",
    }

@app.post("/device/data")
async def receive_device_data(device_id: str, temperature: float, humidity: float):
    """Simula recepcion de datos de IoT (para el background)"""
    return{
        "received":True,
        "device_id":device_id,
        "temperature":temperature,
        "humidity":humidity,
        "message":"Datos recibidos correctamente"
    }
