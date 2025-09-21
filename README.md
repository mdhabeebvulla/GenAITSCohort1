# Weather Tool - FastAPI Application

A simple and beautiful weather application built with FastAPI and HTML that provides real-time weather information for any city worldwide using the OpenWeatherMap API.

## Features

- 🌤️ **Current Weather**: Get real-time temperature, humidity, pressure, wind speed, and visibility
- 📊 **24-Hour Forecast**: View detailed weather forecast for the next 24 hours
- 🌍 **Global Coverage**: Search weather for any city worldwide
- 🎨 **Beautiful UI**: Modern, responsive design with Bootstrap and custom styling
- 🔌 **API Endpoints**: RESTful API for programmatic access

## Prerequisites

- Python 3.7 or higher
- OpenWeatherMap API key (already configured)

## Installation

1. **Clone or download the project files**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Environment Setup**:
   The `.env` file is already configured with:
   - OpenAI API key
   - OpenWeatherMap API key: `cf0eb0841a76115eec2af92a254d8cbc`

## Running the Application

1. **Start the FastAPI server**:
   ```bash
   python main.py
   ```

2. **Access the application**:
   - Open your web browser
   - Navigate to `http://localhost:8000`
   - Enter a city name and click "Get Weather"

## API Endpoints

### Web Interface
- `GET /` - Main weather interface
- `POST /weather` - Get weather information (form submission)

### API Endpoints
- `GET /api/weather/{city}` - Get weather data as JSON
- `GET /docs` - FastAPI automatic documentation (Swagger UI)
- `GET /redoc` - Alternative API documentation

## Usage Examples

### Web Interface
1. Go to `http://localhost:8000`
2. Enter a city name (e.g., "London", "New York", "Tokyo")
3. Click "Get Weather" to see detailed weather information

### API Usage
```bash
# Get weather for London
curl http://localhost:8000/api/weather/London

# Get weather for New York
curl http://localhost:8000/api/weather/New%20York
```

## Project Structure

```
GenaiTools1/
├── main.py                 # FastAPI application
├── requirements.txt        # Python dependencies
├── .env                   # Environment variables
├── workflow.json          # Original n8n workflow
├── templates/             # HTML templates
│   ├── index.html         # Main weather interface
│   ├── weather_result.html # Weather results page
│   └── error.html         # Error page
└── README.md              # This file
```

## Features in Detail

### Current Weather Information
- Temperature (current and feels-like)
- Weather description
- Humidity percentage
- Atmospheric pressure
- Wind speed
- Visibility distance

### 24-Hour Forecast
- 3-hour interval forecasts
- Temperature predictions
- Weather conditions
- Humidity and wind data

### Error Handling
- City not found errors
- API service errors
- Network connectivity issues
- User-friendly error messages

## Technologies Used

- **FastAPI**: Modern, fast web framework for building APIs
- **Jinja2**: Template engine for HTML rendering
- **Bootstrap 5**: CSS framework for responsive design
- **Font Awesome**: Icons and visual elements
- **OpenWeatherMap API**: Weather data provider
- **Python-dotenv**: Environment variable management
- **HTTPX**: Async HTTP client

## Customization

You can customize the application by:

1. **Modifying the UI**: Edit the HTML templates in the `templates/` directory
2. **Adding features**: Extend the `WeatherService` class in `main.py`
3. **Changing styling**: Update the CSS in the HTML templates
4. **API modifications**: Add new endpoints in the FastAPI application

## Troubleshooting

### Common Issues

1. **"City not found" error**: Make sure you're entering a valid city name
2. **API errors**: Check your internet connection and API key validity
3. **Port already in use**: Change the port in `main.py` (line with `uvicorn.run`)

### Getting Help

If you encounter any issues:
1. Check the console output for error messages
2. Verify your internet connection
3. Ensure all dependencies are installed correctly
4. Check that the OpenWeatherMap API key is valid

## License

This project is open source and available under the MIT License.
