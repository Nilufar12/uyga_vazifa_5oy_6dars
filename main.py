import time
import requests
import asyncio
from aiohttp import ClientSession

API_key = '4020fd793da4e0b9b4a2b43328fc2f34'
URL = f"https://openweathermap.org/data/2.5/weather?"


async def weather(city_name):
    parameters = {
        "q": city_name,
        "appid": API_key,
        'units': 'metric'
    }

    try:
        async with ClientSession() as session:
            async with session.get(URL, params=parameters) as response:
                data = await response.json()

                temp = data['main']['temp']
                return f"{city_name()} shahrida {temp} gradus selciy"
    except Exception as e:
        print(f"{city_name} topilmadi!")

cities = [
    "Tokyo",
    "Delhi",
    "Shanghai",
    "Sao Paulo",
    "Mexico City",
    "Cairo",
    "Mumbai",
    "Beijing",
    "Dhaka",
    "Osaka",
    "New York City",
    "Karachi",
    "Buenos Aires",
    "Istanbul",
    "London",
    "Paris",
    "Seoul",
    "Bangkok",
    "Tashkent",
    "Dubai"
]

start = time.time()


async def main(cities):
    task_weather = []
    for city in cities:
        task = asyncio.create_task(weather(city))
        task_weather.append(task)

    for task in task_weather:
        await task


asyncio.run(main(cities))

end = time.time()

print(f"{round(end - start, 4)} vaqt sarflandi!!!")

