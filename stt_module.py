"""
Speech-to-Text modul - převod řeči na text
Podporuje Vosk (offline) pro češtinu
"""
import json
import pyaudio
from vosk import Model, KaldiRecognizer
from config import VOSK_MODEL_PATH, SAMPLE_RATE, CHUNK_SIZE
from colorama import Fore, Style


class VoskSTT:
    """Vosk STT - offline rozpoznávání řeči"""

    def __init__(self):
        print(f"{Fore.YELLOW}Načítám Vosk model...{Style.RESET_ALL}")
        self.model = Model(str(VOSK_MODEL_PATH))
        self.recognizer = KaldiRecognizer(self.model, SAMPLE_RATE)
        self.recognizer.SetWords(True)
        print(f"{Fore.GREEN}✓ Vosk model načten{Style.RESET_ALL}")

    def listen(self, duration_seconds=5):
        """
        Nahraje audio z mikrofonu a převede na text

        Args:
            duration_seconds: Délka nahrávání v sekundách

        Returns:
            str: Rozpoznaný text
        """
        audio = pyaudio.PyAudio()

        try:
            stream = audio.open(
                format=pyaudio.paInt16,
                channels=1,
                rate=SAMPLE_RATE,
                input=True,
                frames_per_buffer=CHUNK_SIZE
            )

            print(f"{Fore.CYAN}🎤 Naslouchám... (mluvte teď){Style.RESET_ALL}")

            frames_to_read = int(SAMPLE_RATE / CHUNK_SIZE * duration_seconds)

            for _ in range(frames_to_read):
                data = stream.read(CHUNK_SIZE, exception_on_overflow=False)
                if self.recognizer.AcceptWaveform(data):
                    pass

            stream.stop_stream()
            stream.close()

            # Získání finálního výsledku
            result = json.loads(self.recognizer.FinalResult())
            text = result.get("text", "")

            if text:
                print(f"{Fore.GREEN}✓ Rozpoznáno: {text}{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}✗ Nic nerozpoznáno{Style.RESET_ALL}")

            return text

        finally:
            audio.terminate()

    def listen_continuous(self):
        """
        Kontinuální naslouchání - čeká na vstup
        Stiskni Enter pro zastavení
        """
        audio = pyaudio.PyAudio()

        try:
            stream = audio.open(
                format=pyaudio.paInt16,
                channels=1,
                rate=SAMPLE_RATE,
                input=True,
                frames_per_buffer=CHUNK_SIZE
            )

            print(f"{Fore.CYAN}🎤 Naslouchám... (stiskni Enter pro ukončení){Style.RESET_ALL}")

            full_text = ""

            while True:
                data = stream.read(CHUNK_SIZE, exception_on_overflow=False)

                if self.recognizer.AcceptWaveform(data):
                    result = json.loads(self.recognizer.Result())
                    text = result.get("text", "")
                    if text:
                        full_text += text + " "
                        print(f"{Fore.YELLOW}  → {text}{Style.RESET_ALL}")

        except KeyboardInterrupt:
            pass
        finally:
            stream.stop_stream()
            stream.close()
            audio.terminate()

        return full_text.strip()


def get_stt_engine():
    """Factory funkce pro získání STT enginu"""
    return VoskSTT()
