# NEO — Voice-Controlled Desktop Assistant

NEO is a Python desktop-assistant prototype that brings together voice input, spoken responses, webcam-based computer vision, hand-gesture scrolling, and a collection of desktop actions.

The project is an exploration of how speech, vision, and desktop automation can work together in one application. It is best treated as a learning prototype rather than a finished desktop product.

## What is implemented

- **Voice input:** Captures microphone audio and converts speech to text with the SpeechRecognition package and Google's speech-recognition service.
- **Voice output:** Generates spoken responses with Edge TTS and plays them through Pygame.
- **Object detection:** Uses OpenCV's DNN module with the included YOLOv3 configuration and COCO labels to identify objects in webcam frames.
- **Hand tracking and scrolling:** Processes webcam input and maps hand movement to scrolling actions.
- **Desktop actions:** Routes recognised commands to selected browser, screenshot, email, and messaging tasks.
- **Conversational responses:** The current response wrapper uses the third-party g4f package and a GPTalk provider. It is not the official OpenAI API and may stop working if that provider changes. Responses are treated as untrusted text only; the application does not execute generated Python.

## How the code is organised

```text
.
├── main.py              # Voice command loop and task routing
├── run.py               # Application entry point
├── head/
│   ├── listen.py        # Microphone input and speech recognition
│   └── speak.py         # Text-to-speech output
├── handcontrolling/    # Webcam hand-control loop
├── handprocessing.py   # Hand-coordinate processing
├── scrollprocessing.py # Gesture-to-scroll mapping
├── identify.py         # YOLOv3 object detection
├── gpt4_free.py        # Conversational-response wrapper
├── requirements.txt    # Python dependencies
└── yolov3.* / coco.names
                        # Object-detection model files
```

## Requirements

- Python
- A working microphone
- A webcam for object detection and gesture controls
- A desktop environment with the required permissions
- Internet access for services that rely on online speech recognition or provider APIs

Some desktop actions are Windows-specific. For example, the note-writing workflow uses notepad.exe; those actions will need adapting before they can run on macOS or Linux.

## Set up

Clone the repository and create a virtual environment:

```bash
git clone https://github.com/Aryan-shikarwar/Neo-Ai-Assistant.git
cd Neo-Ai-Assistant
python -m venv .venv
```

Activate it:

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

Install the dependencies and start the application:

```bash
pip install -r requirements.txt
python run.py
```

Camera, microphone, browser, and messaging permissions may need to be granted separately by your operating system.

## Security note

Do not use this prototype on a machine containing sensitive information without reviewing its automation code first. The conversational flow treats model responses as plain text and does not execute generated code. Desktop automation remains powerful: keep supported actions explicitly allowlisted and require confirmation for destructive or external actions.

Keep credentials and personal information out of source files and Git history.

## Upstream attribution

The MIT license file in this repository retains the copyright notice present in the inherited source. That notice is part of the license and must remain in redistributed copies. This repository is an adaptation; do not remove or replace upstream copyright statements to imply sole authorship.

## License

See [license.md](./license.md) for the license terms.
