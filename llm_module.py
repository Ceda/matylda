"""
LLM modul - zpracování dotazů pomocí AI
Podporuje OpenAI API (s možností přepnout na offline)
"""
import os
import json
import re
from openai import OpenAI
from colorama import Fore, Style
from config import OPENAI_API_KEY, SYSTEM_PROMPT, LLM_ENGINE


class OpenAILLM:
    """OpenAI GPT - online varianta"""

    def __init__(self, api_key=None):
        self.api_key = api_key or OPENAI_API_KEY
        if not self.api_key:
            raise ValueError("OPENAI_API_KEY není nastavený! Nastav ho v .env souboru.")

        self.client = OpenAI(api_key=self.api_key)
        self.conversation_history = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]

        print(f"{Fore.GREEN}✓ OpenAI API připojeno{Style.RESET_ALL}")

    def chat(self, user_input):
        """
        Pošle dotaz do GPT a vrátí odpověď

        Args:
            user_input: Text od uživatele

        Returns:
            dict: {"reply": str, "actions": list} nebo None při chybě
        """
        if not user_input:
            return None

        print(f"{Fore.CYAN}🤔 Matylda přemýšlí...{Style.RESET_ALL}")

        try:
            # Přidání uživatelského vstupu do historie
            self.conversation_history.append({
                "role": "user",
                "content": user_input
            })

            # Volání OpenAI API
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",  # Levnější model, ideální pro POC
                messages=self.conversation_history,
                max_tokens=300,  # Mírně zvýšeno pro JSON + odpověď
                temperature=0.7
            )

            assistant_response = response.choices[0].message.content

            # Přidání odpovědi do historie
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_response
            })

            # Parsování JSON odpovědi
            return self._parse_response(assistant_response)

        except Exception as e:
            print(f"{Fore.RED}✗ Chyba při komunikaci s GPT: {e}{Style.RESET_ALL}")
            return {
                "reply": "Omlouvám se, ale momentálně nemohu odpovědět. Zkus to prosím znovu.",
                "actions": []
            }

    def _parse_response(self, response_text):
        """
        Parsuje JSON odpověď od GPT

        Args:
            response_text: Odpověď od GPT (měla by být JSON)

        Returns:
            dict: {"reply": str, "actions": list}
        """
        try:
            # Pokusíme se najít JSON v odpovědi (může být obalený markdownem)
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                response_text = json_match.group(0)

            data = json.loads(response_text)

            # Validace struktury
            if "reply" not in data:
                raise ValueError("Chybí pole 'reply' v odpovědi")

            # Pokud chybí actions, nastavíme prázdný seznam
            if "actions" not in data:
                data["actions"] = []

            return data

        except (json.JSONDecodeError, ValueError) as e:
            print(f"{Fore.YELLOW}⚠ GPT nevrátilo platný JSON: {e}{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Raw odpověď: {response_text}{Style.RESET_ALL}")

            # Fallback - použij text jako reply
            return {
                "reply": response_text,
                "actions": []
            }

    def reset_conversation(self):
        """Resetuje konverzační historii"""
        self.conversation_history = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]
        print(f"{Fore.YELLOW}Konverzace resetována{Style.RESET_ALL}")


class OfflineLLM:
    """Offline LLM - placeholder pro budoucí implementaci"""

    def __init__(self):
        print(f"{Fore.YELLOW}⚠ Offline LLM není zatím implementovaný{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}💡 Pro offline variantu lze později použít:{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}   - Llama 3 (quantized){Style.RESET_ALL}")
        print(f"{Fore.YELLOW}   - GPT4All{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}   - Mistral 7B{Style.RESET_ALL}")
        raise NotImplementedError("Offline LLM zatím není implementovaný")

    def chat(self, user_input):
        return "Offline režim zatím není dostupný."


def get_llm_engine():
    """Factory funkce pro získání LLM enginu"""
    if LLM_ENGINE == "openai":
        return OpenAILLM()
    elif LLM_ENGINE == "offline":
        return OfflineLLM()
    else:
        raise ValueError(f"Neznámý LLM engine: {LLM_ENGINE}")
