import random


def get_temperature():
    temp = round(random.uniform(20, 35), 1)
    return f"Temperatura atual: {temp}°C"