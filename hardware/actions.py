"""
ActionExecutor - převádí LLM akce na fyzické pohyby
"""
import logging
from typing import List, Optional
from .motor_controller import MotorController

logger = logging.getLogger(__name__)


class ActionExecutor:
    """
    Převádí abstraktní akce z LLM na konkrétní pohyby motorů
    """

    def __init__(self, motor_controller: MotorController):
        self.motor = motor_controller

        # Mapování akcí
        self.action_map = {
            "wave": self._wave,
            "nodYes": self._nod_yes,
            "nodNo": self._nod_no,
            "blink": self._blink,
            "think": self._think,
            "dance": self._dance,
            "celebrate": self._celebrate,
            "sad": self._sad,
            "happy": self._happy,
            "curious": self._curious,
        }

    def execute(self, actions: List[str]) -> None:
        """
        Vykoná seznam akcí

        Args:
            actions: Seznam názvů akcí (např. ["wave", "blink"])
        """
        if not actions:
            return

        logger.info(f"Vykonávám akce: {actions}")

        for action in actions:
            action_func = self.action_map.get(action)

            if action_func:
                try:
                    action_func()
                except Exception as e:
                    logger.error(f"Chyba při akci '{action}': {e}")
            else:
                logger.warning(f"Neznámá akce: {action}")

    # Konkrétní akce

    def _wave(self):
        """Zamává rukou"""
        logger.debug("👋 Wave")
        self.motor.wave_hand(repetitions=3, speed="normal")

    def _nod_yes(self):
        """Přikývne"""
        logger.debug("✓ Nod Yes")
        self.motor.nod_head(repetitions=2, direction="yes")

    def _nod_no(self):
        """Zakroutí hlavou"""
        logger.debug("✗ Nod No")
        self.motor.nod_head(repetitions=2, direction="no")

    def _blink(self):
        """Blikne očima"""
        logger.debug("👁 Blink")
        self.motor.blink_eyes(repetitions=3)

    def _think(self):
        """Gesture přemýšlení (pohyb hlavou nahoru)"""
        logger.debug("🤔 Think")
        self.motor.move_servo(servo_id=2, angle=120, speed=50)  # Hlava nahoru
        # Pak zpět
        self.motor.move_servo(servo_id=2, angle=90, speed=50)

    def _dance(self):
        """Zatančí"""
        logger.debug("💃 Dance")
        self.motor.dance(duration=5)

    def _celebrate(self):
        """Oslavná gesta"""
        logger.debug("🎉 Celebrate")
        self.motor.wave_hand(repetitions=5, speed="fast")
        self.motor.blink_eyes(repetitions=5)

    def _sad(self):
        """Smutné gesto"""
        logger.debug("😢 Sad")
        self.motor.move_servo(servo_id=2, angle=60, speed=30)  # Hlava dolů

    def _happy(self):
        """Šťastné gesto"""
        logger.debug("😊 Happy")
        self.motor.wave_hand(repetitions=2)
        self.motor.blink_eyes(repetitions=2)

    def _curious(self):
        """Zvědavé gesto (naklonění hlavy)"""
        logger.debug("🧐 Curious")
        self.motor.move_servo(servo_id=3, angle=110, speed=50)  # Naklonění doprava
        self.motor.move_servo(servo_id=3, angle=90, speed=50)   # Zpět
