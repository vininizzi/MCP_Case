import random


def get_gpu_status():
    return {
        "usage": random.randint(10, 95),
        "temperature": random.randint(40, 85),
        "fan_speed": random.randint(20, 100)
    }