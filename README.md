# NEO — Voice-Controlled Desktop Assistant

NEO is a Python desktop-assistant prototype that connects voice input, speech output, desktop automation, webcam-based object detection, and gesture-driven scrolling.

It is a local desktop application, not a hosted multi-user AI service. Some features are operating-system-specific and require local hardware access.

## Capabilities

- Voice input through SpeechRecognition.
- Spoken responses through Edge TTS and pygame.
- Webcam object detection using OpenCV's DNN module and YOLO assets.
- Hand-gesture scrolling through webcam input.
- Desktop shortcuts, screenshots, notes, and browser actions.
- Optional email and WhatsApp integrations.
- Conversational responses through the currently configured third-party provider.

## Technology

Python, OpenCV, Selenium, SpeechRecognition, Edge TTS, pygame, PyAutoGUI, and the libraries listed in `requirements.txt`.

## Setup

Use Python 3.10 or 3.11 in a virtual environment. Camera, microphone, browser, and desktop-automation permissions are required.

```bash
git clone https://github.com/Aryan-shikarwar/Neo-Ai-Assistant.git
cd Neo-Ai-Assistant
python -m venv .venv
```

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies and launch:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
python run.py
```

The dependency list is a legacy environment snapshot and may contain packages not required by every feature. A smaller, tested dependency lockfile is a follow-up maintenance task.

## Optional integrations

Copy `.env.example` to `.env` and fill in the values, or set the variables in your shell. NEO loads `.env` at startup. Never commit secrets.

```bash
export NEO_EMAIL="your-address@example.com"
export NEO_EMAIL_APP_PASSWORD="your-gmail-app-password"
export VONAGE_API_KEY="your-vonage-api-key"
export VONAGE_API_SECRET="your-vonage-api-secret"
export VONAGE_WHATSAPP_NUMBER="your-vonage-sandbox-number"
```

The WhatsApp integration currently targets the Vonage sandbox endpoint; it is not a claim of production WhatsApp Business approval.

## Security notes

- Model-generated text is treated as untrusted output and is not executed as Python.
- Email and messaging credentials are loaded from environment variables.
- Desktop automation can control the local machine. Review commands carefully and do not run this prototype on a machine containing sensitive data.
- Use only trusted model providers. The current `g4f` integration relies on an unofficial third-party provider and is not the official OpenAI API.
- The Selenium scraper depends on a third-party web chat interface and may break when that interface changes.

## Validation

```bash
python -m compileall -q .
```

The CI workflow compiles the Python sources and runs unit tests for missing credentials and invalid integration input. Hardware-dependent flows, speech recognition, camera access, and external provider behavior still require manual testing on the target operating system.

## Maintainer

Aryan Kumar — [GitHub](https://github.com/Aryan-shikarwar)
