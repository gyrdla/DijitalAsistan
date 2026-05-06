import pyttsx3
from modules.speech.recognizer import recognize_speech
from modules.utils.text_to_speech import speak  # Önceki adımda oluşturduğumuz konuşma modülü
from modules.speech.command_processor import process_command


if __name__ == "__main__":
    print("Dijital Asistan Aktif!")
    speak("Merhaba! Sesli komutlarınızı dinliyorum.")
    
    while True:
        command = recognize_speech()
        if command:
            response = process_command(command)
            speak(response)
            if "çıkış" in command.lower():
                break
