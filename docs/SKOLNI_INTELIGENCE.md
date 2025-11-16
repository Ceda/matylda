# 📚 Školní inteligence Matyldy

Matylda je teď "školní kamarádka", která umí pomáhat dětem s učivem 1.–5. třídy!

## 🎯 Co Matylda umí

### Matematika
- Sčítání, odčítání, násobení, dělení
- Počítání krok za krokem s vysvětlením
- Slovní úlohy

**Příklady:**
- "Kolik je 25 + 37?"
- "Spočítej 15 krát 8"
- "Mám 10 jablek a dám 3 kamarádovi. Kolik mi jich zbude?"

### Čeština
- Vysvětlení gramatiky (podstatná jména, slovesa, přídavná jména)
- Stavba věty
- Jednoduché pravopisné rady

**Příklady:**
- "Co je to podstatné jméno?"
- "Jak se píše 'bí' nebo 'bý'?"
- "Co je podmět?"

### Přírodověda
- Zvířata, rostliny, příroda
- Voda, vzduch, počasí
- Lidské tělo (základy)

**Příklady:**
- "Proč prší?"
- "Co je to fotosyntéza?"
- "Jak dýchají ryby?"

### Vlastivěda
- Zeměpis ČR a světa
- Hory, řeky, města
- Základní fakta o světě

**Příklady:**
- "Jaké jsou tři nejvyšší hory na světě?"
- "Kde je Plzeň?"
- "Kolik má Česko obyvatel?"

## 🔐 Bezpečnost

Matylda má zabudované filtry:
- ✅ Odmítá nevhodný obsah
- ✅ Přesměruje na školní témata
- ✅ Mluví přátelsky, ale bezpečně
- ✅ Odpovědi přizpůsobené věku 6-11 let

**Při nevhodné otázce:**
```
"Tohle téma není vhodné, ale klidně se mě zeptej třeba
na přírodu, matematiku nebo zvířata!"
```

## 🎭 Akce a gesta

Matylda může dělat akce podle odpovědi:

| Akce | Kdy se používá |
|------|----------------|
| `blink` | Běžná odpověď |
| `wave` | Pozdrav, vysvětlení |
| `nodYes` | Potvrzení, správná odpověď |
| `nodNo` | Upozornění, oprava |
| `think` | Složitější výpočet nebo vysvětlení |

## 🧪 Testování

Spusť testovací skript:

```bash
python test_skolni_inteligence.py
```

Test prožene různé typy otázek a ukáže, jak Matylda odpovídá.

## 💻 Technické detaily

### JSON odpověď
Matylda vrací odpovědi ve struktuře:

```json
{
  "reply": "25 plus 37 je 62. Když sečteš desítky a pak jednotky, krásně to vyjde!",
  "actions": ["nodYes"]
}
```

### Systémový prompt
Celý prompt je v `config.py`:
- Definuje osobnost Matyldy
- Nastavuje bezpečnostní pravidla
- Určuje formát odpovědi (JSON)

### Parsování
`llm_module.py` automaticky:
1. Volá GPT API
2. Parsuje JSON odpověď
3. Validuje strukturu
4. Vrací dict s `reply` a `actions`

### Zobrazení v main.py
Všechny tři režimy (jednoduchý, kontinuální, testovací):
1. Získají text od uživatele
2. Pošlou do LLM
3. Extrahují `reply` a `actions`
4. Zobrazí akce (zatím jen text, později servo)
5. Přečtou odpověď (TTS)

## 🚀 Použití v kódu

```python
from llm_module import get_llm_engine

llm = get_llm_engine()
response = llm.chat("Kolik je 2 + 2?")

# response = {
#   "reply": "2 plus 2 jsou 4!",
#   "actions": ["nodYes"]
# }

print(response["reply"])  # Text odpovědi
print(response["actions"])  # Seznam akcí
```

## 📝 Příklady odpovědí

### Matematika
```
Ty: "Kolik je 25 + 37?"
Matylda: "25 plus 37 je 62. Když sečteš desítky a pak jednotky, krásně to vyjde!"
Akce: nodYes
```

### Zeměpis
```
Ty: "Jaké jsou tři nejvyšší hory na světě?"
Matylda: "Nejvyšší je Mount Everest. Pak K2 a třetí je Kančendženga. Všechny jsou moc vysoké a plné sněhu!"
Akce: blink
```

### Čeština
```
Ty: "Vysvětli mi, co je podstatné jméno"
Matylda: "Podstatné jméno je slovo, které něco pojmenovává. Třeba 'pes', 'škola' nebo 'Matylda'!"
Akce: wave
```

### Přírodověda
```
Ty: "Proč prší?"
Matylda: "Voda se z tepla mění na páru, stoupá do mraků a tam se ochladí. Když je jí moc, spadne dolů jako déšť."
Akce: nodYes
```

## 🔧 Rozšíření

### Přidání nových akcí
1. Uprav `SYSTEM_PROMPT` v `config.py` (seznam možných akcí)
2. Implementuj fyzické akce (servo, LEDs) v `main.py`

### Rozšíření učiva
Uprav `SYSTEM_PROMPT` a přidej:
- Další předměty (hudební výchova, výtvarná výchova)
- Vyšší třídy (6.-9.)
- Specifické téma (třeba jen matematika)

### Vlastní bezpečnostní pravidla
V `SYSTEM_PROMPT` můžeš přidat:
- Filtrování specifických témat
- Vlastní odpovědi na nevhodný obsah
- Různé úrovně upozornění

---

**Vytvořeno:** 2025-11-16
**Verze:** 1.0
**Status:** ✅ Funkční
