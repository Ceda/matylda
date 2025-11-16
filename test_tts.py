#!/usr/bin/env python3
"""
Test OpenAI TTS - rychlý test hlasu
"""
from colorama import Fore, Style, init
from dotenv import load_dotenv
from tts_module import get_tts_engine

# Init
load_dotenv()
init(autoreset=True)


def test_tts():
    """Testuje TTS engine"""
    print(f"\n{Fore.CYAN}{'='*50}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}TEST TTS ENGINU{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*50}{Style.RESET_ALL}\n")

    # Inicializace TTS
    print(f"{Fore.YELLOW}Inicializuji TTS...{Style.RESET_ALL}")
    tts = get_tts_engine()

    # Testovací věty
    test_sentences = [
        "Ahoj! Jsem Matylda, tvoje školní kamarádka.",
        "Dvacet pět plus třicet sedm je šedesát dva.",
        "Nejvyšší horou světa je Mount Everest.",
        "Rád ti pomohu s učením!"
    ]

    print(f"\n{Fore.GREEN}TTS připraveno! Testuji různé věty...{Style.RESET_ALL}\n")

    for i, sentence in enumerate(test_sentences, 1):
        print(f"{Fore.YELLOW}[{i}/{len(test_sentences)}]{Style.RESET_ALL}")
        tts.speak(sentence)
        print(f"{Fore.CYAN}{'─'*50}{Style.RESET_ALL}\n")

        if i < len(test_sentences):
            input(f"{Fore.YELLOW}[Enter pro další...]{Style.RESET_ALL} ")

    print(f"{Fore.GREEN}✓ Test TTS dokončen!{Style.RESET_ALL}\n")


if __name__ == "__main__":
    try:
        test_tts()
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}Test přerušen.{Style.RESET_ALL}")
    except Exception as e:
        print(f"\n{Fore.RED}Chyba: {e}{Style.RESET_ALL}")
        import traceback
        traceback.print_exc()
