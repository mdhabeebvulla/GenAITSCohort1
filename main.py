from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import httpx
import os
from dotenv import load_dotenv
import uvicorn

# Load environment variables
load_dotenv()

app = FastAPI(title="Weather Tool", description="A simple weather application using OpenWeatherMap API")

# Mount static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Get API key from environment
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")

class WeatherService:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "http://api.openweathermap.org/data/2.5"
    
    async def get_current_weather(self, city: str) -> dict:
        """Get current weather for a city"""
        try:
            async with httpx.AsyncClient() as client:
                url = f"{self.base_url}/weather"
                params = {
                    "q": city,
                    "units": "metric",
                    "appid": self.api_key
                }
                response = await client.get(url, params=params)
                response.raise_for_status()
                return response.json()
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                raise HTTPException(status_code=404, detail="City not found")
            else:
                raise HTTPException(status_code=500, detail="Weather service error")
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error fetching weather: {str(e)}")
    
    async def get_weather_forecast(self, city: str) -> dict:
        """Get 5-day weather forecast for a city"""
        try:
            async with httpx.AsyncClient() as client:
                url = f"{self.base_url}/forecast"
                params = {
                    "q": city,
                    "units": "metric",
                    "appid": self.api_key
                }
                response = await client.get(url, params=params)
                response.raise_for_status()
                return response.json()
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                raise HTTPException(status_code=404, detail="City not found")
            else:
                raise HTTPException(status_code=500, detail="Weather service error")
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error fetching forecast: {str(e)}")

# Initialize weather service
weather_service = WeatherService(OPENWEATHER_API_KEY)

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Serve the main weather interface"""
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/weather", response_class=HTMLResponse)
async def get_weather(request: Request, city: str = Form(...)):
    """Get weather information for a city"""
    try:
        current_weather = await weather_service.get_current_weather(city)
        forecast = await weather_service.get_weather_forecast(city)
        
        # Process current weather data
        weather_data = {
            "city": current_weather["name"],
            "country": current_weather["sys"]["country"],
            "temperature": round(current_weather["main"]["temp"]),
            "feels_like": round(current_weather["main"]["feels_like"]),
            "humidity": current_weather["main"]["humidity"],
            "pressure": current_weather["main"]["pressure"],
            "description": current_weather["weather"][0]["description"].title(),
            "icon": current_weather["weather"][0]["icon"],
            "wind_speed": current_weather["wind"]["speed"],
            "visibility": current_weather.get("visibility", 0) / 1000,  # Convert to km
        }
        
        # Process forecast data (next 5 days, 3-hour intervals)
        forecast_data = []
        for item in forecast["list"][:8]:  # Next 24 hours (8 * 3-hour intervals)
            forecast_data.append({
                "datetime": item["dt_txt"],
                "temperature": round(item["main"]["temp"]),
                "description": item["weather"][0]["description"].title(),
                "icon": item["weather"][0]["icon"],
                "humidity": item["main"]["humidity"],
                "wind_speed": item["wind"]["speed"]
            })
        
        return templates.TemplateResponse("weather_result.html", {
            "request": request,
            "weather": weather_data,
            "forecast": forecast_data
        })
        
    except HTTPException as e:
        return templates.TemplateResponse("error.html", {
            "request": request,
            "error": e.detail
        })

@app.get("/api/weather/{city}")
async def get_weather_api(city: str):
    """API endpoint to get weather data as JSON"""
    try:
        current_weather = await weather_service.get_current_weather(city)
        return {
            "city": current_weather["name"],
            "country": current_weather["sys"]["country"],
            "temperature": round(current_weather["main"]["temp"]),
            "feels_like": round(current_weather["main"]["feels_like"]),
            "humidity": current_weather["main"]["humidity"],
            "pressure": current_weather["main"]["pressure"],
            "description": current_weather["weather"][0]["description"].title(),
            "icon": current_weather["weather"][0]["icon"],
            "wind_speed": current_weather["wind"]["speed"],
            "visibility": current_weather.get("visibility", 0) / 1000,
        }
    except HTTPException as e:
        raise e

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
