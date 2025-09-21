#!/usr/bin/env python3
"""
Simple test script to verify the weather API functionality
"""

import asyncio
import httpx
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

async def test_weather_api():
    """Test the weather API endpoints"""
    base_url = "http://localhost:8000"
    
    async with httpx.AsyncClient() as client:
        try:
            # Test 1: Check if the main page loads
            print("Testing main page...")
            response = await client.get(f"{base_url}/")
            print(f"Main page status: {response.status_code}")
            
            # Test 2: Test API endpoint with a known city
            print("\nTesting weather API for London...")
            response = await client.get(f"{base_url}/api/weather/London")
            print(f"API status: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print(f"City: {data['city']}, {data['country']}")
                print(f"Temperature: {data['temperature']}°C")
                print(f"Description: {data['description']}")
                print(f"Humidity: {data['humidity']}%")
                print("✅ API test successful!")
            else:
                print(f"❌ API test failed: {response.text}")
                
        except httpx.ConnectError:
            print("❌ Could not connect to the server. Make sure the FastAPI app is running.")
        except Exception as e:
            print(f"❌ Error during testing: {e}")

if __name__ == "__main__":
    print("Weather API Test Script")
    print("=" * 30)
    asyncio.run(test_weather_api())
