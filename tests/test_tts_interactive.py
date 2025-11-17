#!/usr/bin/env python3
"""
Interaktivní test OpenAI + TTS - ptej se Matyldy a poslouchej odpovědi
"""
import sys
from pathlib import Path

# Přidej parent adresář do Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# Načti .env PŘED importem modulů
from dotenv import load_dotenv
load_dotenv(project_root / ".env")

from colorama import Fore, Style, init
from llm_module import OpenAILLM
from tts_module import get_tts_engine

# Init
init(autoreset=True)


def interactive_chat_test():
    """Interaktivní chat s Matyldou - OpenAI + TTS"""
    print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}INTERAKTIVNÍ CHAT S MATYLDOU (OpenAI + TTS){Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")

    # Inicializace OpenAI
    print(f"{Fore.YELLOW}Inicializuji OpenAI LLM...{Style.RESET_ALL}")
    try:
        llm = OpenAILLM()
    except Exception as e:
        print(f"{Fore.RED}✗ Chyba inicializace OpenAI: {e}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Ujisti se, že máš OPENAI_API_KEY v .env souboru!{Style.RESET_ALL}")
        return

    # Inicializace TTS
    print(f"{Fore.YELLOW}Inicializuji TTS engine...{Style.RESET_ALL}")
    try:
        tts = get_tts_engine()
    except Exception as e:
        print(f"{Fore.RED}✗ Chyba inicializace TTS: {e}{Style.RESET_ALL}")
        return

    print(f"\n{Fore.GREEN}✓ Vše připraveno!{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}Ptej se Matyldy nebo zadej 'q' pro konec{Style.RESET_ALL}\n")
    print(f"{Fore.CYAN}{'─'*60}{Style.RESET_ALL}\n")

    # Interaktivní smyčka
    while True:
        try:
            # Zadání otázky
            question = input(f"{Fore.BLUE}👤 Ty: {Style.RESET_ALL}")

            # Konec
            if question.lower() in ['q', 'quit', 'exit', 'konec']:
                print(f"\n{Fore.YELLOW}Ukončuji...{Style.RESET_ALL}")
                break

            # Prázdný vstup
            if not question.strip():
                print(f"{Fore.YELLOW}⚠ Zeptej se na něco!{Style.RESET_ALL}\n")
                continue

            # Poslání do GPT
            response = llm.chat(question)

            if response and "reply" in response:
                reply_text = response["reply"]
                actions = response.get("actions", [])

                print(f"{Fore.GREEN}🤖 Matylda: {reply_text}{Style.RESET_ALL}")
                if actions:
                    print(f"{Fore.MAGENTA}🎭 Akce: {', '.join(actions)}{Style.RESET_ALL}")
                print()

                # Přečtení odpovědi
                tts.speak(reply_text)
            else:
                print(f"{Fore.RED}✗ Nepodařilo se získat odpověď{Style.RESET_ALL}")

            print(f"\n{Fore.CYAN}{'─'*60}{Style.RESET_ALL}\n")

        except KeyboardInterrupt:
            print(f"\n\n{Fore.YELLOW}Test přerušen.{Style.RESET_ALL}")
            break
        except Exception as e:
            print(f"{Fore.RED}✗ Chyba: {e}{Style.RESET_ALL}\n")
            import traceback
            traceback.print_exc()

    print(f"{Fore.GREEN}Nashledanou!{Style.RESET_ALL}\n")


if __name__ == "__main__":
    try:
        interactive_chat_test()
    except Exception as e:
        print(f"\n{Fore.RED}Chyba: {e}{Style.RESET_ALL}")
        import traceback
        traceback.print_exc()
