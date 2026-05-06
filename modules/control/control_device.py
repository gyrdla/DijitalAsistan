from flask import Flask
import requests

app = Flask(__name__)

@app.route("/led/on")
def turn_on_led():
    # LED açma işlemi
    print("LED açıldı")
    return "LED açıldı"

@app.route("/led/off")
def turn_off_led():
    # LED kapama işlemi
    print("LED kapandı")
    return "LED kapandı"


def process_command(command):
    command = command.lower()
    
    if "led aç" in command:
        response = requests.get("http://<cihaz_ip_adresi>:5000/led/on")
        return "LED açıldı."
    
    elif "led kapa" in command:
        response = requests.get("http://<cihaz_ip_adresi>:5000/led/off")
        return "LED kapandı."
    
    # Diğer komutlar burada
    else:
        return "Bu komutu anlayamadım."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
