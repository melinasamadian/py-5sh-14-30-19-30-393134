



import random

def get_weather():
    weather = random.choice(["sunny","rainy","snowy"])

    if weather == "sunny":
        temperature = random.randint(25,40)
    elif weather == "rainy":
        temperature = random.randint(5,15)
    else:
        temperature = random.randint(-10,3)

    return weather,temperature