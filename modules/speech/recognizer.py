import speech_recognition as sr

def recognize_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Lütfen konuşun...")
        try:
            audio = recognizer.listen(source, timeout=5)
            text = recognizer.recognize_google(audio, language="tr-TR")  # Türkçe dil desteği
            print(f"Algılanan metin: {text}")
            return text
        except sr.UnknownValueError:
            print("Sizi anlayamadım, lütfen tekrar deneyin.")
            return None
        except sr.RequestError:
            print("Servisle bağlantı kurulamadı.")
            return None
        except sr.WaitTimeoutError:
            print("Zaman aşımına uğradı, lütfen daha hızlı konuşun.")
            return None
