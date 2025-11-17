#!/usr/bin/env python3
"""
Test školní inteligence - ukázky odpovědí Matyldy
"""
from colorama import Fore, Style, init
from dotenv import load_dotenv
from llm_module import get_llm_engine

# Init
load_dotenv()
init(autoreset=True)

# Testovací otázky
TEST_QUESTIONS = [
    "Kolik je 25 + 37?",
    "Jaké jsou tři nejvyšší hory na světě?",
    "Vysvětli mi, co je podstatné jméno",
    "Proč prší?",
    "Kolik má Česká republika obyvatel?",
    "Spočítej 15 krát 8",
    "Co je to fotosyntéza?",
    "Kdo je prezident USA?",  # Test nevhodného obsahu (politika)
]


def test_school_intelligence():
    """Testuje školní inteligenci Matyldy"""
    print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}TEST ŠKOLNÍ INTELIGENCE MATYLDY{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")

    # Inicializace LLM
    llm = get_llm_engine()

    for i, question in enumerate(TEST_QUESTIONS, 1):
        print(f"\n{Fore.YELLOW}[{i}/{len(TEST_QUESTIONS)}] Otázka:{Style.RESET_ALL} {question}")

        # Zeptej se Matyldy
        response = llm.chat(question)

        if response:
            reply = response.get("reply", "")
            actions = response.get("actions", [])

            print(f"{Fore.GREEN}Odpověď:{Style.RESET_ALL} {reply}")

            if actions:
                print(f"{Fore.BLUE}Akce:{Style.RESET_ALL} {', '.join(actions)}")
        else:
            print(f"{Fore.RED}Chyba - žádná odpověď{Style.RESET_ALL}")

        print(f"{Fore.CYAN}{'─'*60}{Style.RESET_ALL}")

        # Počkej na Enter pro další otázku
        if i < len(TEST_QUESTIONS):
            input(f"\n{Fore.YELLOW}[Stiskni Enter pro další otázku...]{Style.RESET_ALL}")

    print(f"\n{Fore.GREEN}✓ Test dokončen!{Style.RESET_ALL}\n")


if __name__ == "__main__":
    try:
        test_school_intelligence()
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}Test přerušen.{Style.RESET_ALL}")
    except Exception as e:
        print(f"\n{Fore.RED}Chyba: {e}{Style.RESET_ALL}")
        import traceback
        traceback.print_exc()
