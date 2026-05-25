import json


with open("data/tasks.json", "r", encoding="utf-8") as f:
    TASKS = json.load(f)



def get_tasks():
    return TASKS