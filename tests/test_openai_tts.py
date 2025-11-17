#!/usr/bin/env python3
"""
Test OpenAI LLM + TTS - kompletní tok dotaz -> odpověď -> řeč
"""
import sys
from pathlib import Path

# Přidej parent adresář do Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# DŮLEŽITÉ: načti .env PŘED importem modulů (config.py načítá env variables při importu)
from dotenv import load_dotenv
load_dotenv(project_root / ".env")

from colorama import Fore, Style, init
from llm_module import OpenAILLM
from tts_module import get_tts_engine

# Init
init(autoreset=True)


def test_openai_with_tts():
    """Testuje OpenAI LLM + TTS pipeline"""
    print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}TEST OPENAI LLM + TTS{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")

    # Inicializace OpenAI LLM
    print(f"{Fore.YELLOW}Inicializuji OpenAI LLM...{Style.RESET_ALL}")
    try:
        llm = OpenAILLM()
    except Exception as e:
        print(f"{Fore.RED}✗ Chyba inicializace OpenAI: {e}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Ujisti se, že máš OPENAI_API_KEY v .env souboru!{Style.RESET_ALL}")
        return

    # Inicializace TTS
    print(f"{Fore.YELLOW}Inicializuji TTS engine...{Style.RESET_ALL}\n")
    try:
        tts = get_tts_engine()
    except Exception as e:
        print(f"{Fore.RED}✗ Chyba inicializace TTS: {e}{Style.RESET_ALL}")
        return

    # Testovací otázky
    test_questions = [
        "Ahoj Matyldo! Jak se máš?",
        "Kolik je pět plus sedm?",
        "Co víš o dinosaurech?",
        "Můžeš mi pomoci s učením?"
    ]

    print(f"{Fore.GREEN}✓ Vše připraveno! Testuji kompletní tok...{Style.RESET_ALL}\n")
    print(f"{Fore.CYAN}{'─'*60}{Style.RESET_ALL}\n")

    for i, question in enumerate(test_questions, 1):
        print(f"{Fore.YELLOW}[Test {i}/{len(test_questions)}]{Style.RESET_ALL}")
        print(f"{Fore.BLUE}👤 Otázka: {question}{Style.RESET_ALL}\n")

        # 1. Pošli dotaz do OpenAI
        response = llm.chat(question)

        if response and "reply" in response:
            reply_text = response["reply"]
            actions = response.get("actions", [])

            print(f"{Fore.GREEN}🤖 Odpověď: {reply_text}{Style.RESET_ALL}")
            if actions:
                print(f"{Fore.MAGENTA}🎭 Akce: {', '.join(actions)}{Style.RESET_ALL}")
            print()

            # 2. Přeč odpověď pomocí TTS
            tts.speak(reply_text)
        else:
            print(f"{Fore.RED}✗ Nepodařilo se získat odpověď{Style.RESET_ALL}")

        print(f"\n{Fore.CYAN}{'─'*60}{Style.RESET_ALL}\n")

        if i < len(test_questions):
            input(f"{Fore.YELLOW}[Enter pro další test...]{Style.RESET_ALL} ")
            print()

    print(f"{Fore.GREEN}✓ Test OpenAI + TTS dokončen!{Style.RESET_ALL}\n")


if __name__ == "__main__":
    try:
        test_openai_with_tts()
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}Test přerušen.{Style.RESET_ALL}")
    except Exception as e:
        print(f"\n{Fore.RED}Chyba: {e}{Style.RESET_ALL}")
        import traceback
        traceback.print_exc()
