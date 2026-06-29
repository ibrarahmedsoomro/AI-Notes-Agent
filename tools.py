import requests


def weather():

    url = "https://api.open-meteo.com/v1/forecast?latitude=24.86&longitude=67.01&current=temperature_2m,relative_humidity_2m,wind_speed_10m"

    response = requests.get(url)

    data = response.json()

    current = data["current"]

    return f"""
🌤 Weather Report

Temperature : {current["temperature_2m"]}°C
Humidity    : {current["relative_humidity_2m"]}%
Wind Speed  : {current["wind_speed_10m"]} km/h
"""


def save_note(note):

    with open("notes.txt", "a") as file:
        file.write(note + "\n")

    return "✅ Note Saved Successfully."


def show_notes():

    try:
        with open("notes.txt", "r") as file:
            notes = file.read()

        if notes.strip() == "":
            return "📂 No Notes Found."

        return notes

    except FileNotFoundError:
        return "❌ notes.txt file not found."


def clear_notes():

    with open("notes.txt", "w") as file:
        pass

    return "🗑 All Notes Deleted."