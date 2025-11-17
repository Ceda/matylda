#!/usr/bin/env python3
"""
Test Google Cloud TTS - zkouška českého hlasu
"""
import os
from colorama import Fore, Style

def test_google_tts():
    """Test Google TTS s českým hlasem"""
    print(f"{Fore.CYAN}=== Test Google Cloud TTS ==={Style.RESET_ALL}\n")

    # Zkontroluj credentials
    credentials = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
    if not credentials:
        print(f"{Fore.RED}✗ GOOGLE_APPLICATION_CREDENTIALS není nastavené!{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Nastav v .env souboru:{Style.RESET_ALL}")
        print(f"GOOGLE_APPLICATION_CREDENTIALS=/cesta/k/credentials.json")
        return

    print(f"{Fore.GREEN}✓ Credentials: {credentials}{Style.RESET_ALL}\n")

    try:
        from tts_module import GoogleTTS

        # Vytvoř TTS engine
        print(f"{Fore.YELLOW}Inicializuji Google TTS...{Style.RESET_ALL}")
        tts = GoogleTTS()

        # Testovací texty
        texty = [
            "Ahoj, jsem Matylda!",
            "Umím mluvit česky pomocí Google Cloud.",
            "Kolik je dva plus tři? Správně, pět!",
            "Rád ti pomohu s učením.",
        ]

        print(f"\n{Fore.CYAN}Přehrávám testovací texty:{Style.RESET_ALL}\n")

        for i, text in enumerate(texty, 1):
            print(f"\n{Fore.YELLOW}[{i}/{len(texty)}]{Style.RESET_ALL}")
            tts.speak(text)

        print(f"\n{Fore.GREEN}✓ Test dokončen!{Style.RESET_ALL}")

    except Exception as e:
        print(f"\n{Fore.RED}✗ Chyba: {e}{Style.RESET_ALL}")
        print(f"\n{Fore.YELLOW}Troubleshooting:{Style.RESET_ALL}")
        print("1. Zkontroluj že máš nainstalované: pip install google-cloud-texttospeech")
        print("2. Ověř že credentials.json existuje a je platný")
        print("3. Zkontroluj že máš povolené Cloud Text-to-Speech API")
        print("4. Ověř internetové připojení")


if __name__ == "__main__":
    # Načti .env soubor
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except:
        pass

    test_google_tts()
