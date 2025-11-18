#!/usr/bin/env python3
"""
MATYLDA - AI asistent s fyzickým tělem
Rozšířená verze s podporou hardware (Arduino/STM32) a API serverem
"""
import sys
import time
import asyncio
import threading
import logging
from colorama import Fore, Style, init
from dotenv import load_dotenv

# Načtení proměnných prostředí
load_dotenv()

# Import modulů
from stt_module import get_stt_engine
from tts_module import get_tts_engine
from llm_module import get_llm_engine
from hardware import MotorController, ActionExecutor
import config

# Inicializace
init(autoreset=True)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def print_banner():
    """Vytiskne uvítací banner"""
    banner = f"""
{Fore.CYAN}╔═══════════════════════════════════════════╗
║                                           ║
║        🤖  MATYLDA AI ASISTENT  🤖       ║
║                                           ║
║     Hlas → Text → AI → Text → Hlas       ║
║              + Hardware Control           ║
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
  {Fore.GREEN}4{Style.RESET_ALL} - Spustit API server (PWA ovládání)
  {Fore.GREEN}r{Style.RESET_ALL} - Reset konverzace
  {Fore.GREEN}h{Style.RESET_ALL} - Test hardware
  {Fore.GREEN}q{Style.RESET_ALL} - Ukončit

Vyber režim: """
    return menu


def simple_mode(stt, llm, tts, action_executor):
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

        # 3. Vykonej akce
        reply_text = response.get("reply", "")
        actions = response.get("actions", [])

        if actions:
            print(f"{Fore.BLUE}🎭 Akce: {', '.join(actions)}{Style.RESET_ALL}")
            if action_executor:
                action_executor.execute(actions)

        # 4. TTS - Odpověď
        tts.speak(reply_text)

        print(f"\n{Fore.CYAN}{'─'*50}{Style.RESET_ALL}")


def continuous_mode(stt, llm, tts, action_executor):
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

            # 3. Vykonej akce
            reply_text = response.get("reply", "")
            actions = response.get("actions", [])

            if actions:
                print(f"{Fore.BLUE}🎭 Akce: {', '.join(actions)}{Style.RESET_ALL}")
                if action_executor:
                    action_executor.execute(actions)

            # 4. TTS - Odpověď
            tts.speak(reply_text)

            print(f"\n{Fore.CYAN}{'─'*50}{Style.RESET_ALL}")
            time.sleep(1)

    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}Ukončuji kontinuální režim...{Style.RESET_ALL}")
        tts.speak("Měj se hezky!")


def test_mode(llm, tts, action_executor):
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

        # Akce a odpověď
        reply_text = response.get("reply", "")
        actions = response.get("actions", [])

        print(f"{Fore.MAGENTA}Matylda: {reply_text}{Style.RESET_ALL}")

        if actions:
            print(f"{Fore.BLUE}🎭 Akce: {', '.join(actions)}{Style.RESET_ALL}")
            if action_executor:
                action_executor.execute(actions)

        tts.speak(reply_text)

        print(f"\n{Fore.CYAN}{'─'*50}{Style.RESET_ALL}")


def test_hardware(motor_controller, action_executor):
    """
    Test hardware - otestuje všechny pohyby
    """
    print(f"\n{Fore.CYAN}{'='*50}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}TEST HARDWARE{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*50}{Style.RESET_ALL}\n")

    if not config.HARDWARE_ENABLED:
        print(f"{Fore.YELLOW}⚠ Hardware je vypnutý (simulační režim){Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Nastav HARDWARE_ENABLED=true v .env pro aktivaci{Style.RESET_ALL}")

    tests = [
        ("Zamávání", lambda: action_executor.execute(["wave"])),
        ("Přikývnutí", lambda: action_executor.execute(["nodYes"])),
        ("Zakroucení hlavou", lambda: action_executor.execute(["nodNo"])),
        ("Bliknutí", lambda: action_executor.execute(["blink"])),
        ("Reset pozice", lambda: motor_controller.reset_position()),
    ]

    for name, func in tests:
        print(f"{Fore.YELLOW}Test: {name}...{Style.RESET_ALL}")
        func()
        time.sleep(1)
        print(f"{Fore.GREEN}✓ Hotovo{Style.RESET_ALL}\n")

    print(f"{Fore.GREEN}✓ Všechny testy dokončeny!{Style.RESET_ALL}")


def run_api_server(motor_controller, action_executor, llm, tts):
    """
    Spustí API server v samostatném vlákně
    """
    print(f"\n{Fore.CYAN}{'='*50}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}SPOUŠTÍM API SERVER{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*50}{Style.RESET_ALL}\n")

    try:
        import uvicorn
        from api.server import init_app

        # Inicializuj FastAPI s našimi enginy
        app = init_app(motor_controller, action_executor, llm, tts)

        print(f"{Fore.GREEN}✓ API server spuštěn{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}📱 PWA dostupná na:{Style.RESET_ALL}")
        print(f"   http://localhost:{config.API_PORT}/app/")
        print(f"   http://<raspberry-ip>:{config.API_PORT}/app/")
        print(f"\n{Fore.YELLOW}Stiskni Ctrl+C pro ukončení{Style.RESET_ALL}\n")

        # Spusť server
        uvicorn.run(
            app,
            host=config.API_HOST,
            port=config.API_PORT,
            log_level="info"
        )

    except ImportError:
        print(f"{Fore.RED}✗ Chybí fastapi nebo uvicorn{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Nainstaluj: pip install fastapi uvicorn{Style.RESET_ALL}")
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}Server ukončen{Style.RESET_ALL}")


def main():
    """Hlavní funkce"""
    print_banner()

    # Inicializace modulů
    print(f"{Fore.YELLOW}Inicializuji Matyldu...{Style.RESET_ALL}\n")

    try:
        # Hardware
        print(f"{Fore.CYAN}[1/5] Hardware Controller...{Style.RESET_ALL}")
        motor_controller = MotorController(
            port=config.SERIAL_PORT,
            baudrate=config.SERIAL_BAUDRATE,
            enabled=config.HARDWARE_ENABLED
        )
        action_executor = ActionExecutor(motor_controller)

        # STT
        print(f"\n{Fore.CYAN}[2/5] Speech-to-Text...{Style.RESET_ALL}")
        stt = get_stt_engine()

        # LLM
        print(f"\n{Fore.CYAN}[3/5] AI Engine...{Style.RESET_ALL}")
        llm = get_llm_engine()

        # TTS
        print(f"\n{Fore.CYAN}[4/5] Text-to-Speech...{Style.RESET_ALL}")
        tts = get_tts_engine()

        print(f"\n{Fore.GREEN}✓ Matylda je připravena!{Style.RESET_ALL}\n")

        # Hlavní smyčka
        while True:
            choice = input(print_menu()).strip().lower()

            if choice == '1':
                simple_mode(stt, llm, tts, action_executor)
            elif choice == '2':
                continuous_mode(stt, llm, tts, action_executor)
            elif choice == '3':
                test_mode(llm, tts, action_executor)
            elif choice == '4':
                run_api_server(motor_controller, action_executor, llm, tts)
            elif choice == 'h':
                test_hardware(motor_controller, action_executor)
            elif choice == 'r':
                llm.reset_conversation()
            elif choice == 'q':
                print(f"\n{Fore.YELLOW}👋 Nashledanou!{Style.RESET_ALL}")
                tts.speak("Nashledanou!")
                motor_controller.close()
                break
            else:
                print(f"{Fore.RED}Neplatná volba. Zkus to znovu.{Style.RESET_ALL}")

    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Program ukončen uživatelem.{Style.RESET_ALL}")
        if motor_controller:
            motor_controller.close()
    except Exception as e:
        print(f"\n{Fore.RED}✗ Chyba: {e}{Style.RESET_ALL}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
