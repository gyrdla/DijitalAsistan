import json

def get_scientific_data():
    with open('scientific_data.json', 'r') as file:
        data = json.load(file)
    return data
import json

def get_scientific_data(planet):
    try:
        with open('data/scientific_data.json', 'r') as file:
            data = json.load(file)
        
        planet_data = data.get(planet.lower())
        
        if planet_data:
            temperature = planet_data["temperature"]
            atmosphere = planet_data["atmosphere"]
            gravity = planet_data["gravity"]
            return f"{planet.capitalize()} gezegeninin sıcaklığı: {temperature}, atmosferi: {atmosphere}, yerçekimi: {gravity}."
        else:
            return f"{planet.capitalize()} hakkında veri bulunamadı."
    
    except FileNotFoundError:
        return "Bilimsel veriler dosyası bulunamadı."
