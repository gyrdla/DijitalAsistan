
from modules.data.scientific_data import get_scientific_data

def process_command(command):
    command = command.lower()

    # Bilimsel verilerle ilgili komutlar
    if "mars" in command:
        return get_scientific_data("mars")
    elif "venus" in command:
        return get_scientific_data("venus")
    elif "earth" in command or "dünya" in command:
        return get_scientific_data("earth")

    # Diğer komutlar
    elif "led aç" in command:
        return "LED açıldı."

    elif "led kapa" in command:
        return "LED kapandı."

    else:
        return "Bu komutu anlayamadım."




# modules/speech/command_processor.py

def process_command(command):
    # Komut işleme işlevini burada tanımla
    print(f"Processing command: {command}")

def process_command(command):
    command = command.lower()  # Komutları küçük harfe çeviriyoruz

    if "merhaba" in command:
        return "Merhaba! Size nasıl yardımcı olabilirim?"

    elif "hava durumu" in command:
        # Buraya hava durumu API'si entegre edilebilir
        return "Bugün hava güneşli, sıcaklık 25 derece."

    elif "bilimsel veri" in command:
        # Bilimsel verilerle ilgili örnek bir işlem yapılabilir
        return "Bugün elde edilen yeni bilimsel veriler hakkında bir araştırma yapıyorum."

    elif "çıkış" in command:
        return "Görüşmek üzere!"

    else:
        return "Bu komutu anlayamadım, lütfen başka bir şey söyleyin."
