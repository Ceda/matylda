#!/usr/bin/env python3
"""
Test audio zařízení - mikrofon a reproduktor
"""
import pyaudio
import sys
from colorama import Fore, Style, init

init(autoreset=True)

def test_audio_devices():
    """Zobrazí dostupná audio zařízení"""
    print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}TEST AUDIO ZAŘÍZENÍ{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")

    audio = pyaudio.PyAudio()

    print(f"{Fore.YELLOW}Počet zařízení: {audio.get_device_count()}{Style.RESET_ALL}\n")

    # Výchozí vstupní zařízení
    try:
        default_input = audio.get_default_input_device_info()
        print(f"{Fore.GREEN}✓ Výchozí MIKROFON:{Style.RESET_ALL}")
        print(f"  Název: {default_input['name']}")
        print(f"  Index: {default_input['index']}")
        print(f"  Sample Rate: {int(default_input['defaultSampleRate'])} Hz")
        print(f"  Kanály: {default_input['maxInputChannels']}")
    except Exception as e:
        print(f"{Fore.RED}✗ Mikrofon nenalezen: {e}{Style.RESET_ALL}")

    print()

    # Výchozí výstupní zařízení
    try:
        default_output = audio.get_default_output_device_info()
        print(f"{Fore.GREEN}✓ Výchozí REPRODUKTOR:{Style.RESET_ALL}")
        print(f"  Název: {default_output['name']}")
        print(f"  Index: {default_output['index']}")
        print(f"  Sample Rate: {int(default_output['defaultSampleRate'])} Hz")
        print(f"  Kanály: {default_output['maxOutputChannels']}")
    except Exception as e:
        print(f"{Fore.RED}✗ Reproduktor nenalezen: {e}{Style.RESET_ALL}")

    print(f"\n{Fore.CYAN}{'─'*60}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}Všechna dostupná zařízení:{Style.RESET_ALL}\n")

    for i in range(audio.get_device_count()):
        info = audio.get_device_info_by_index(i)
        print(f"[{i}] {info['name']}")
        print(f"    In: {info['maxInputChannels']}, Out: {info['maxOutputChannels']}")

    audio.terminate()

    print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")


def test_microphone():
    """Test nahrávání z mikrofonu"""
    print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}TEST MIKROFONU{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")

    audio = pyaudio.PyAudio()

    try:
        stream = audio.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=16000,
            input=True,
            frames_per_buffer=1024
        )

        print(f"{Fore.GREEN}✓ Mikrofon funguje!{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}🎤 Zkus něco říct... (2 sekundy){Style.RESET_ALL}\n")

        # Nahrát 2 sekundy
        for _ in range(0, int(16000 / 1024 * 2)):
            data = stream.read(1024, exception_on_overflow=False)

        stream.stop_stream()
        stream.close()

        print(f"{Fore.GREEN}✓ Test dokončen!{Style.RESET_ALL}")

    except Exception as e:
        print(f"{Fore.RED}✗ Chyba: {e}{Style.RESET_ALL}")
    finally:
        audio.terminate()

    print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")


def test_speaker():
    """Test reproduktoru"""
    print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}TEST REPRODUKTORU{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")

    import os
    import subprocess

    is_mac = os.uname().sysname == 'Darwin'

    try:
        if is_mac:
            print(f"{Fore.YELLOW}🔊 Zkouším přehrát test...{Style.RESET_ALL}\n")
            subprocess.run(['say', 'Ahoj, jsem Matylda. Reproduktor funguje.'], check=True)
            print(f"\n{Fore.GREEN}✓ Reproduktor funguje!{Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}🔊 Zkouším přehrát test...{Style.RESET_ALL}\n")
            subprocess.run(['espeak', 'Test'], check=True)
            print(f"\n{Fore.GREEN}✓ Reproduktor funguje!{Style.RESET_ALL}")
    except FileNotFoundError:
        print(f"{Fore.RED}✗ TTS příkaz nenalezen{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}✗ Chyba: {e}{Style.RESET_ALL}")

    print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")


if __name__ == "__main__":
    print(f"""
{Fore.CYAN}╔═══════════════════════════════════════════════════════╗
║                                                       ║
║           🔊 TEST AUDIO SYSTÉMU - MATYLDA 🎤         ║
║                                                       ║
╚═══════════════════════════════════════════════════════╝{Style.RESET_ALL}
""")

    # Test všech zařízení
    test_audio_devices()

    # Test mikrofonu
    test_microphone()

    # Test reproduktoru
    test_speaker()

    print(f"{Fore.GREEN}✅ Všechny testy dokončeny!{Style.RESET_ALL}\n")
