"""
Text-to-Speech modul - převod textu na řeč
Podporuje OpenAI TTS (online) a Piper (offline) pro češtinu
"""
import os
import subprocess
import tempfile
import wave
import pyaudio
from pathlib import Path
from colorama import Fore, Style
from openai import OpenAI
from google.cloud import texttospeech
from config import TTS_ENGINE, OPENAI_API_KEY


class OpenAITTS:
    """OpenAI TTS - online syntéza řeči (vysoká kvalita)"""

    def __init__(self, api_key=None):
        self.api_key = api_key or OPENAI_API_KEY
        if not self.api_key:
            raise ValueError("OPENAI_API_KEY není nastavený! Nastav ho v .env souboru.")

        self.client = OpenAI(api_key=self.api_key)

        # Inicializace PyAudio pro přehrávání
        self.audio = pyaudio.PyAudio()

        print(f"{Fore.GREEN}✓ OpenAI TTS připraveno (hlas: nova){Style.RESET_ALL}")

    def speak(self, text):
        """
        Převede text na řeč pomocí OpenAI TTS a přehraje

        Args:
            text: Text k přečtení
        """
        if not text:
            return

        print(f"{Fore.MAGENTA}🔊 Matylda říká: {text}{Style.RESET_ALL}")

        try:
            # Generování řeči pomocí OpenAI TTS
            response = self.client.audio.speech.create(
                model="tts-1",  # nebo "tts-1-hd" pro vyšší kvalitu
                voice="nova",   # Ženský hlas (další: alloy, echo, fable, onyx, shimmer)
                input=text,
                speed=1.0       # Rychlost (0.25 - 4.0)
            )

            # Uložení do dočasného souboru
            with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as temp_file:
                temp_path = temp_file.name
                response.stream_to_file(temp_path)

            # Přehrání pomocí PyAudio (nebo systémového přehrávače)
            self._play_audio(temp_path)

            # Smazání dočasného souboru
            os.unlink(temp_path)

        except Exception as e:
            print(f"{Fore.RED}✗ Chyba TTS: {e}{Style.RESET_ALL}")

    def _play_audio(self, audio_path):
        """Přehraje audio soubor"""
        try:
            # Na Macu použij afplay (nejjednodušší)
            if os.uname().sysname == 'Darwin':
                subprocess.run(['afplay', audio_path], check=True)
            else:
                # Linux - mpg123 nebo ffplay
                try:
                    subprocess.run(['mpg123', '-q', audio_path], check=True)
                except FileNotFoundError:
                    subprocess.run(['ffplay', '-nodisp', '-autoexit', audio_path], check=True)
        except Exception as e:
            print(f"{Fore.RED}✗ Chyba přehrávání audio: {e}{Style.RESET_ALL}")

    def __del__(self):
        """Cleanup PyAudio"""
        if hasattr(self, 'audio'):
            self.audio.terminate()


class GoogleTTS:
    """Google Cloud TTS - online syntéza řeči (vysoká kvalita, české hlasy)"""

    def __init__(self, credentials_path=None):
        """
        Inicializace Google Cloud TTS

        Args:
            credentials_path: Cesta k JSON souboru s Google Cloud credentials
                            (nebo nastav GOOGLE_APPLICATION_CREDENTIALS env variable)
        """
        # Nastavení credentials pokud jsou zadané
        if credentials_path:
            os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = credentials_path

        # Inicializace klienta
        try:
            self.client = texttospeech.TextToSpeechClient()

            # Inicializace PyAudio pro přehrávání
            self.audio = pyaudio.PyAudio()

            # Nastavení českého hlasu
            self.voice = texttospeech.VoiceSelectionParams(
                language_code="cs-CZ",
                name="cs-CZ-Standard-A",  # Ženský hlas (další: cs-CZ-Standard-A)
                ssml_gender=texttospeech.SsmlVoiceGender.FEMALE
            )

            # Konfigurace audio výstupu
            self.audio_config = texttospeech.AudioConfig(
                audio_encoding=texttospeech.AudioEncoding.MP3,
                speaking_rate=1.0,  # Rychlost (0.25 - 4.0)
                pitch=0.0           # Výška hlasu (-20.0 až 20.0)
            )

            print(f"{Fore.GREEN}✓ Google Cloud TTS připraveno (hlas: cs-CZ-Wavenet-A){Style.RESET_ALL}")

        except Exception as e:
            raise ValueError(f"Chyba inicializace Google TTS: {e}")

    def speak(self, text):
        """
        Převede text na řeč pomocí Google Cloud TTS a přehraje

        Args:
            text: Text k přečtení
        """
        if not text:
            return

        print(f"{Fore.MAGENTA}🔊 Matylda říká: {text}{Style.RESET_ALL}")

        try:
            # Vytvoření požadavku
            synthesis_input = texttospeech.SynthesisInput(text=text)

            # Generování řeči
            response = self.client.synthesize_speech(
                input=synthesis_input,
                voice=self.voice,
                audio_config=self.audio_config
            )

            # Uložení do dočasného souboru
            with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as temp_file:
                temp_path = temp_file.name
                temp_file.write(response.audio_content)

            # Přehrání pomocí systémového přehrávače
            self._play_audio(temp_path)

            # Smazání dočasného souboru
            os.unlink(temp_path)

        except Exception as e:
            print(f"{Fore.RED}✗ Chyba Google TTS: {e}{Style.RESET_ALL}")

    def _play_audio(self, audio_path):
        """Přehraje audio soubor"""
        try:
            # Na Macu použij afplay
            if os.uname().sysname == 'Darwin':
                subprocess.run(['afplay', audio_path], check=True)
            else:
                # Linux - mpg123 nebo ffplay
                try:
                    subprocess.run(['mpg123', '-q', audio_path], check=True)
                except FileNotFoundError:
                    subprocess.run(['ffplay', '-nodisp', '-autoexit', audio_path], check=True)
        except Exception as e:
            print(f"{Fore.RED}✗ Chyba přehrávání audio: {e}{Style.RESET_ALL}")

    def __del__(self):
        """Cleanup PyAudio"""
        if hasattr(self, 'audio'):
            self.audio.terminate()


class PiperTTS:
    """Piper TTS - offline syntéza řeči"""

    def __init__(self):
        print(f"{Fore.YELLOW}Inicializuji Piper TTS...{Style.RESET_ALL}")
        # Pro POC použijeme systémový TTS (pyttsx3)
        # Piper vyžaduje dodatečnou instalaci binárky
        try:
            import pyttsx3
            self.engine = pyttsx3.init()

            # Pokus o nastavení českého hlasu
            voices = self.engine.getProperty('voices')
            for voice in voices:
                if 'czech' in voice.name.lower() or 'cs' in voice.id.lower():
                    self.engine.setProperty('voice', voice.id)
                    break

            # Nastavení rychlosti a hlasitosti
            self.engine.setProperty('rate', 150)  # Rychlost
            self.engine.setProperty('volume', 0.9)  # Hlasitost

            print(f"{Fore.GREEN}✓ TTS engine připraven{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}✗ Chyba inicializace TTS: {e}{Style.RESET_ALL}")
            raise

    def speak(self, text):
        """
        Převede text na řeč a přehraje

        Args:
            text: Text k přečtení
        """
        if not text:
            return

        print(f"{Fore.MAGENTA}🔊 Matylda říká: {text}{Style.RESET_ALL}")

        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print(f"{Fore.RED}✗ Chyba přehrávání: {e}{Style.RESET_ALL}")


class SimpleTTS:
    """Záložní TTS pomocí systémových příkazů (Mac)"""

    def __init__(self):
        print(f"{Fore.YELLOW}Inicializuji systémový TTS...{Style.RESET_ALL}")
        self.is_mac = os.uname().sysname == 'Darwin'
        print(f"{Fore.GREEN}✓ TTS engine připraven{Style.RESET_ALL}")

    def speak(self, text):
        """
        Převede text na řeč pomocí systémového TTS

        Args:
            text: Text k přečtení
        """
        if not text:
            return

        print(f"{Fore.MAGENTA}🔊 Matylda říká: {text}{Style.RESET_ALL}")

        try:
            if self.is_mac:
                # Mac má vestavěný TTS
                subprocess.run(['say', '-v', 'Zuzana', text], check=True)
            else:
                # Linux - použijeme espeak nebo festival
                subprocess.run(['espeak', '-v', 'cs', text], check=True)
        except FileNotFoundError:
            # Fallback na základní say nebo espeak
            try:
                subprocess.run(['say', text], check=True)
            except:
                print(f"{Fore.RED}✗ TTS není dostupný{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}✗ Chyba přehrávání: {e}{Style.RESET_ALL}")


def get_tts_engine():
    """Factory funkce pro získání TTS enginu"""
    if TTS_ENGINE == "openai":
        try:
            return OpenAITTS()
        except Exception as e:
            print(f"{Fore.RED}✗ OpenAI TTS selhalo: {e}{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}⚠ Použiji záložní TTS{Style.RESET_ALL}")
            return SimpleTTS()
    elif TTS_ENGINE == "google":
        try:
            # Zkus načíst cestu k credentials z env variable
            credentials_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
            return GoogleTTS(credentials_path=credentials_path)
        except Exception as e:
            print(f"{Fore.RED}✗ Google TTS selhalo: {e}{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}⚠ Použiji záložní TTS{Style.RESET_ALL}")
            return SimpleTTS()
    elif TTS_ENGINE == "piper":
        try:
            return PiperTTS()
        except:
            print(f"{Fore.YELLOW}⚠ Použiji záložní TTS{Style.RESET_ALL}")
            return SimpleTTS()
    else:
        # Výchozí - zkusíme postupně
        try:
            return OpenAITTS()
        except:
            try:
                return GoogleTTS()
            except:
                try:
                    return PiperTTS()
                except:
                    return SimpleTTS()
