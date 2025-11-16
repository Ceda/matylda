#!/usr/bin/env python3
"""
MATYLDA - POC AI asistent pro děti
Kompletní audio pipeline: Hlas → Text → GPT → Text → Hlas
"""
import sys
import time
from colorama import Fore, Style, init
from dotenv import load_dotenv

# Načtení proměnných prostředí
load_dotenv()

# Import modulů
from stt_module import get_stt_engine
from tts_module import get_tts_engine
from llm_module import get_llm_engine


# Inicializace colorama
init(autoreset=True)


def print_banner():
    """Vytiskne uvítací banner"""
    banner = f"""
{Fore.CYAN}╔═══════════════════════════════════════════╗
║                                           ║
║        🤖  MATYLDA AI ASISTENT  🤖       ║
║                                           ║
║     Hlas → Text → AI → Text → Hlas       ║
║                                           ║
╚═══════════════════════════════════════════╝{Style.RESET_ALL}
    """
    print(banner)


def print_menu():
    """Vytiskne hlavní menu"""
    menu = f"""
{Fore.YELLOW}Režimy:{Style.RESET_ALL}
  {Fore.GREEN}1{Style.RESET_ALL} - Jednoduchý režim (stiskni Enter → mluv 5s → odpověď)
  {Fore.GREEN}2{Style.RESET_ALL} - Kontinuální režim (neustále naslouchá)
  {Fore.GREEN}3{Style.RESET_ALL} - Testovací režim (psaný text místo řeči)
  {Fore.GREEN}r{Style.RESET_ALL} - Reset konverzace
  {Fore.GREEN}q{Style.RESET_ALL} - Ukončit

Vyber režim: """
    return menu


def simple_mode(stt, llm, tts):
    """
    Jednoduchý režim - jeden dotaz za druhým
    """
    print(f"\n{Fore.CYAN}{'='*50}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}JEDNODUCHÝ REŽIM{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}Stiskni Enter pro nahrávání (5s), nebo 'q' pro návrat{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*50}{Style.RESET_ALL}\n")

    while True:
        user_input = input(f"\n{Fore.GREEN}[Enter pro start / q pro konec]: {Style.RESET_ALL}")

        if user_input.lower() == 'q':
            break

        # 1. STT - Poslouchání
        text = stt.listen(duration_seconds=5)

        if not text:
            print(f"{Fore.RED}Nerozuměla jsem. Zkus to znovu.{Style.RESET_ALL}")
            continue

        # 2. LLM - Zpracování
        response = llm.chat(text)

        if not response:
            continue

        # 3. TTS - Odpověď
        reply_text = response.get("reply", "")
        actions = response.get("actions", [])

        # Zobraz akce (zatím jen výpis, později můžeš ovládat servo)
        if actions:
            print(f"{Fore.BLUE}🎭 Akce: {', '.join(actions)}{Style.RESET_ALL}")

        tts.speak(reply_text)

        print(f"\n{Fore.CYAN}{'─'*50}{Style.RESET_ALL}")


def continuous_mode(stt, llm, tts):
    """
    Kontinuální režim - neustále naslouchá
    """
    print(f"\n{Fore.CYAN}{'='*50}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}KONTINUÁLNÍ REŽIM{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}Matylda neustále naslouchá. Ctrl+C pro ukončení.{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*50}{Style.RESET_ALL}\n")

    tts.speak("Ahoj! Jsem Matylda. Můžeš se mě na cokoli zeptat.")

    try:
        while True:
            # 1. STT - Poslouchání
            text = stt.listen(duration_seconds=5)

            if not text:
                time.sleep(0.5)
                continue

            # 2. LLM - Zpracování
            response = llm.chat(text)

            if not response:
                continue

            # 3. TTS - Odpověď
            reply_text = response.get("reply", "")
            actions = response.get("actions", [])

            # Zobraz akce (zatím jen výpis, později můžeš ovládat servo)
            if actions:
                print(f"{Fore.BLUE}🎭 Akce: {', '.join(actions)}{Style.RESET_ALL}")

            tts.speak(reply_text)

            print(f"\n{Fore.CYAN}{'─'*50}{Style.RESET_ALL}")
            time.sleep(1)

    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}Ukončuji kontinuální režim...{Style.RESET_ALL}")
        tts.speak("Měj se hezky!")


def test_mode(llm, tts):
    """
    Testovací režim - psaný text místo řeči
    """
    print(f"\n{Fore.CYAN}{'='*50}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}TESTOVACÍ REŽIM{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}Piš otázky místo mluvení. Prázdný řádek = konec.{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*50}{Style.RESET_ALL}\n")

    tts.speak("Testovací režim aktivován")

    while True:
        text = input(f"\n{Fore.GREEN}Ty: {Style.RESET_ALL}")

        if not text or text.lower() in ['q', 'quit', 'exit']:
            break

        # LLM - Zpracování
        response = llm.chat(text)

        if not response:
            continue

        # TTS - Odpověď
        reply_text = response.get("reply", "")
        actions = response.get("actions", [])

        print(f"{Fore.MAGENTA}Matylda: {reply_text}{Style.RESET_ALL}")

        # Zobraz akce (zatím jen výpis, později můžeš ovládat servo)
        if actions:
            print(f"{Fore.BLUE}🎭 Akce: {', '.join(actions)}{Style.RESET_ALL}")

        tts.speak(reply_text)

        print(f"\n{Fore.CYAN}{'─'*50}{Style.RESET_ALL}")


def main():
    """Hlavní funkce"""
    print_banner()

    # Inicializace modulů
    print(f"{Fore.YELLOW}Inicializuji Matyldu...{Style.RESET_ALL}\n")

    try:
        # STT
        print(f"{Fore.CYAN}[1/3] Speech-to-Text...{Style.RESET_ALL}")
        stt = get_stt_engine()

        # LLM
        print(f"\n{Fore.CYAN}[2/3] AI Engine...{Style.RESET_ALL}")
        llm = get_llm_engine()

        # TTS
        print(f"\n{Fore.CYAN}[3/3] Text-to-Speech...{Style.RESET_ALL}")
        tts = get_tts_engine()

        print(f"\n{Fore.GREEN}✓ Matylda je připravena!{Style.RESET_ALL}\n")

        # Hlavní smyčka
        while True:
            choice = input(print_menu()).strip().lower()

            if choice == '1':
                simple_mode(stt, llm, tts)
            elif choice == '2':
                continuous_mode(stt, llm, tts)
            elif choice == '3':
                test_mode(llm, tts)
            elif choice == 'r':
                llm.reset_conversation()
            elif choice == 'q':
                print(f"\n{Fore.YELLOW}👋 Nashledanou!{Style.RESET_ALL}")
                tts.speak("Nashledanou!")
                break
            else:
                print(f"{Fore.RED}Neplatná volba. Zkus to znovu.{Style.RESET_ALL}")

    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Program ukončen uživatelem.{Style.RESET_ALL}")
    except Exception as e:
        print(f"\n{Fore.RED}✗ Chyba: {e}{Style.RESET_ALL}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
