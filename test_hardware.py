#!/usr/bin/env python3
"""
Jednoduchý test hardware bez závislostí na STT/TTS/LLM
"""
import time
import sys
from colorama import Fore, Style, init
from hardware import MotorController, ActionExecutor
import config

init(autoreset=True)

def print_header():
    print(f"\n{Fore.CYAN}{'='*50}")
    print(f"  🤖  MATYLDA HARDWARE TEST")
    print(f"{'='*50}{Style.RESET_ALL}\n")

def test_connection(motor):
    """Test spojení s Arduinem"""
    print(f"{Fore.YELLOW}[1/5] Test spojení...{Style.RESET_ALL}")

    if not config.HARDWARE_ENABLED:
        print(f"{Fore.YELLOW}⚠  Simulační režim (HARDWARE_ENABLED=false){Style.RESET_ALL}")
        print(f"{Fore.YELLOW}   Nastav HARDWARE_ENABLED=true v .env pro skutečný HW{Style.RESET_ALL}")
    else:
        status = motor.get_status()
        if status:
            print(f"{Fore.GREEN}✓  Arduino online (uptime: {status.get('uptime', 0)}ms){Style.RESET_ALL}")
        else:
            print(f"{Fore.RED}✗  Arduino neodpovídá{Style.RESET_ALL}")
            return False

    print()
    return True

def test_servos(motor):
    """Test jednotlivých serv"""
    print(f"{Fore.YELLOW}[2/5] Test serv...{Style.RESET_ALL}")

    servos = [
        (0, "Pravá ruka"),
        (1, "Levá ruka"),
        (2, "Hlava pan"),
        (3, "Hlava tilt"),
    ]

    for servo_id, name in servos:
        print(f"   Testing {name} (Servo {servo_id})...", end=" ")

        # Pohyb tam a zpět
        motor.move_servo(servo_id, 120, speed=80)
        time.sleep(0.5)
        motor.move_servo(servo_id, 90, speed=80)
        time.sleep(0.3)

        print(f"{Fore.GREEN}✓{Style.RESET_ALL}")

    print()

def test_actions(actions):
    """Test akcí"""
    print(f"{Fore.YELLOW}[3/5] Test akcí...{Style.RESET_ALL}")

    tests = [
        ("wave", "Zamávání"),
        ("nodYes", "Přikývnutí"),
        ("nodNo", "Zakroucení hlavou"),
        ("blink", "Bliknutí"),
    ]

    for action, name in tests:
        print(f"   {name}...", end=" ")
        actions.execute([action])
        time.sleep(1)
        print(f"{Fore.GREEN}✓{Style.RESET_ALL}")

    print()

def test_complex(actions):
    """Test komplexních pohybů"""
    print(f"{Fore.YELLOW}[4/5] Test komplexních pohybů...{Style.RESET_ALL}")

    print(f"   Šťastný gesture...", end=" ")
    actions.execute(["happy"])
    time.sleep(1.5)
    print(f"{Fore.GREEN}✓{Style.RESET_ALL}")

    print(f"   Smutný gesture...", end=" ")
    actions.execute(["sad"])
    time.sleep(1.5)
    print(f"{Fore.GREEN}✓{Style.RESET_ALL}")

    print()

def test_reset(motor):
    """Test resetu pozice"""
    print(f"{Fore.YELLOW}[5/5] Reset pozice...{Style.RESET_ALL}")

    motor.reset_position()
    time.sleep(1)

    print(f"{Fore.GREEN}✓  Všechna serva v home pozici{Style.RESET_ALL}")
    print()

def interactive_mode(motor, actions):
    """Interaktivní režim pro testování"""
    print(f"\n{Fore.CYAN}{'='*50}")
    print(f"  INTERAKTIVNÍ REŽIM")
    print(f"{'='*50}{Style.RESET_ALL}\n")

    print(f"Dostupné příkazy:")
    print(f"  {Fore.GREEN}wave{Style.RESET_ALL}      - Zamávej")
    print(f"  {Fore.GREEN}nod{Style.RESET_ALL}       - Přikývni")
    print(f"  {Fore.GREEN}shake{Style.RESET_ALL}     - Zakrouť hlavou")
    print(f"  {Fore.GREEN}blink{Style.RESET_ALL}     - Blikni")
    print(f"  {Fore.GREEN}dance{Style.RESET_ALL}     - Zatanči")
    print(f"  {Fore.GREEN}happy{Style.RESET_ALL}     - Šťastný")
    print(f"  {Fore.GREEN}sad{Style.RESET_ALL}       - Smutný")
    print(f"  {Fore.GREEN}reset{Style.RESET_ALL}     - Reset pozice")
    print(f"  {Fore.GREEN}status{Style.RESET_ALL}    - Zobraz status")
    print(f"  {Fore.GREEN}servo ID ANGLE{Style.RESET_ALL} - Pohni servem (př. 'servo 0 120')")
    print(f"  {Fore.GREEN}q{Style.RESET_ALL}         - Konec\n")

    action_map = {
        'wave': ['wave'],
        'nod': ['nodYes'],
        'shake': ['nodNo'],
        'blink': ['blink'],
        'dance': ['dance'],
        'happy': ['happy'],
        'sad': ['sad'],
    }

    while True:
        try:
            cmd = input(f"{Fore.CYAN}matylda>{Style.RESET_ALL} ").strip().lower()

            if not cmd:
                continue

            if cmd == 'q':
                break

            if cmd == 'reset':
                motor.reset_position()
                print(f"{Fore.GREEN}✓ Reset{Style.RESET_ALL}")

            elif cmd == 'status':
                status = motor.get_status()
                if status:
                    print(f"{Fore.GREEN}Status:{Style.RESET_ALL}")
                    for key, val in status.items():
                        print(f"  {key}: {val}")
                else:
                    print(f"{Fore.RED}Nelze získat status{Style.RESET_ALL}")

            elif cmd.startswith('servo'):
                parts = cmd.split()
                if len(parts) >= 3:
                    servo_id = int(parts[1])
                    angle = int(parts[2])
                    motor.move_servo(servo_id, angle, speed=100)
                    print(f"{Fore.GREEN}✓ Servo {servo_id} → {angle}°{Style.RESET_ALL}")
                else:
                    print(f"{Fore.RED}Použití: servo ID ANGLE{Style.RESET_ALL}")

            elif cmd in action_map:
                actions.execute(action_map[cmd])
                print(f"{Fore.GREEN}✓ {cmd}{Style.RESET_ALL}")

            else:
                print(f"{Fore.RED}Neznámý příkaz: {cmd}{Style.RESET_ALL}")

        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"{Fore.RED}Chyba: {e}{Style.RESET_ALL}")

def main():
    print_header()

    # Inicializace
    print(f"{Fore.CYAN}Inicializuji hardware...{Style.RESET_ALL}\n")

    motor = MotorController(
        port=config.SERIAL_PORT,
        baudrate=config.SERIAL_BAUDRATE,
        enabled=config.HARDWARE_ENABLED
    )

    actions = ActionExecutor(motor)

    # Automatické testy
    print(f"{Fore.CYAN}AUTOMATICKÉ TESTY{Style.RESET_ALL}\n")

    if test_connection(motor):
        test_servos(motor)
        test_actions(actions)
        test_complex(actions)
        test_reset(motor)

        print(f"{Fore.GREEN}✓ VŠECHNY TESTY ÚSPĚŠNÉ!{Style.RESET_ALL}\n")

        # Nabídni interaktivní režim
        choice = input(f"Chceš interaktivní režim? [y/n]: ").strip().lower()
        if choice == 'y':
            interactive_mode(motor, actions)

    # Cleanup
    motor.close()
    print(f"\n{Fore.YELLOW}Nashledanou!{Style.RESET_ALL}\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Test ukončen{Style.RESET_ALL}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Fore.RED}Chyba: {e}{Style.RESET_ALL}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
