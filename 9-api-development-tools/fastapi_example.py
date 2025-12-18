from fastapi import FastAPI, BackgroundTasks, HTTPException
from pydantic import BaseModel, Field
from typing import List
import logging
from datetime import datetime

app = FastAPI()

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Data storage (in-memory for this example)
weather_data = []
processed_data = []

class WeatherReading(BaseModel):
    station_id: str
    temperature: float = Field(..., ge=-50, le=60)
    humidity: float = Field(..., ge=0, le=100)
    wind_speed: float = Field(..., ge=0)
    timestamp: datetime

class ProcessedWeatherData(BaseModel):
    station_id: str
    avg_temperature: float
    avg_humidity: float
    max_wind_speed: float
    data_points: int

def process_weather_data(station_id: str):
    station_data = [d for d in weather_data if d.station_id == station_id]
    if not station_data:
        return None
    
    avg_temp = sum(d.temperature for d in station_data) / len(station_data)
    avg_humidity = sum(d.humidity for d in station_data) / len(station_data)
    max_wind = max(d.wind_speed for d in station_data)
    
    processed = ProcessedWeatherData(
        station_id=station_id,
        avg_temperature=round(avg_temp, 2),
        avg_humidity=round(avg_humidity, 2),
        max_wind_speed=round(max_wind, 2),
        data_points=len(station_data)
    )
    processed_data.append(processed)
    logger.info(f"Processed data for station {station_id}")

@app.post("/weather")
async def add_weather_data(reading: WeatherReading, background_tasks: BackgroundTasks):
    weather_data.append(reading)
    background_tasks.add_task(process_weather_data, reading.station_id)
    logger.info(f"Received data from station {reading.station_id}")
    return {"status": "Data received"}

@app.get("/weather/{station_id}", response_model=ProcessedWeatherData)
async def get_processed_data(station_id: str):
    data = next((d for d in processed_data if d.station_id == station_id), None)
    if not data:
        raise HTTPException(status_code=404, detail="Station data not found")
    return data

@app.get("/stations", response_model=List[str])
async def get_stations():
    return list(set(d.station_id for d in weather_data))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)