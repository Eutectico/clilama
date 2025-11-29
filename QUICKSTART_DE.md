# 🚀 Schnellstart-Anleitung (Deutsch)

## Installation & Einrichtung

```bash
# 1. Virtual Environment erstellen
python -m venv venv
source venv/bin/activate  # Auf Windows: venv\Scripts\activate

# 2. Abhängigkeiten installieren
pip install -e ".[dev]"
```

## Erstes Test-Modell herunterladen

### Option 1: Mit Helper-Script (Einfachste Methode)

```bash
python download_test_model.py
```

Wähle dann:
- `tinylama` - Empfohlen für erste Tests (600 MB)
- `qwen-0.5b` - Kleinstes Modell (350 MB)
- `phi2` - Bessere Qualität (1.6 GB)
- `all` - Alle herunterladen

### Option 2: Direkter Download von HuggingFace

**TinyLlama (Empfohlen):**
```bash
clilama models install \
  https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF/resolve/main/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf \
  --name tinylama
```

**Qwen 0.5B (Kleinste Option):**
```bash
clilama models install \
  https://huggingface.co/Qwen/Qwen2-0.5B-Instruct-GGUF/resolve/main/qwen2-0_5b-instruct-q4_k_m.gguf \
  --name qwen-0.5b
```

**Phi-2 (Bessere Qualität):**
```bash
clilama models install \
  https://huggingface.co/TheBloke/phi-2-GGUF/resolve/main/phi-2.Q4_K_M.gguf \
  --name phi2
```

### Option 3: Manueller Download

1. Gehe zu HuggingFace: https://huggingface.co/TheBloke
2. Suche nach GGUF-Modellen (z.B. "TinyLlama GGUF")
3. Lade eine `.gguf` Datei herunter (empfohlen: Q4_K_M Quantisierung)
4. Installiere lokal:

```bash
clilama models install /pfad/zur/datei.gguf --name mein-modell
```

## Verwendung

### Installierte Modelle anzeigen

```bash
clilama models list
```

### Einzelnen Prompt ausführen

```bash
clilama run tinylama "Schreibe ein Haiku über Python"
```

### Interaktiver Chat-Modus

```bash
clilama shell tinylama
```

Im Shell-Modus:
- Schreibe deine Nachrichten und drücke Enter
- Tippe `exit` oder drücke Ctrl+D zum Beenden

### Mit Piping

```bash
echo "Fasse diesen Text zusammen: ..." | clilama run tinylama
```

### Mit Parametern

```bash
# Temperatur anpassen (0.0 = deterministisch, 1.0 = kreativ)
clilama run tinylama "Erzähle eine Geschichte" --temperature 0.9

# Maximale Tokens begrenzen
clilama run tinylama "Beschreibe KI" --max-tokens 100

# Streaming deaktivieren
clilama run tinylama "Hallo" --no-stream
```

## Modell-Empfehlungen nach Anwendungsfall

| Anwendungsfall | Modell | Größe | Grund |
|---------------|--------|-------|-------|
| Entwicklung/Tests | TinyLlama 1.1B | 600 MB | Schnell, geringer RAM-Verbrauch |
| Minimale Größe | Qwen 0.5B | 350 MB | Kleinste Option |
| Bessere Qualität | Phi-2 2.7B | 1.6 GB | Gute Balance |
| Produktiv | Llama-3.2 3B | 2 GB | Moderne Architektur |

## HuggingFace GGUF-Modelle finden

1. Besuche https://huggingface.co/models
2. Suche nach: `GGUF <modellname>`
3. Beliebte Quellen:
   - **TheBloke** - Viele quantisierte Modelle
   - **Qwen** - Offizielle Qwen-Modelle
   - **bartowski** - Neuere Quantisierungen

4. Wähle eine Quantisierung:
   - **Q4_K_M** - Empfohlen (gute Balance)
   - **Q5_K_M** - Bessere Qualität
   - **Q3_K_M** - Kleiner, weniger Qualität
   - **Q8_0** - Beste Qualität, größte Datei

5. Kopiere den Download-Link:
   - Klicke auf die `.gguf` Datei
   - Rechtsklick auf "download" → Link kopieren
   - URL sollte enden mit: `.../resolve/main/model.gguf`

## Problemlösung

### "Model not found"
```bash
# Liste installierte Modelle
clilama models list

# Prüfe das Modell-Verzeichnis
ls ~/.clilama/models/
```

### "Module not found"
```bash
# Stelle sicher, dass Virtual Environment aktiviert ist
source venv/bin/activate

# Installiere erneut
pip install -e ".[dev]"
```

### llama-cpp-python Installation schlägt fehl
```bash
# Installiere Build-Dependencies (Linux/Mac)
# Ubuntu/Debian:
sudo apt-get install build-essential python3-dev

# Mac:
brew install cmake

# Dann versuche erneut:
pip install llama-cpp-python
```

## Nächste Schritte

- Probiere verschiedene Modelle aus
- Experimentiere mit Temperaturen und Parametern
- Integriere clilama in deine Skripte
- Erweitere mit eigenen Backends in `src/clilama/backends/`

Viel Erfolg! 🦙
