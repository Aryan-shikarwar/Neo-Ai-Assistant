# NEO - Voice-Controlled Desktop Assistant

NEO is a Python desktop-assistant prototype that combines microphone-based command input, spoken responses, desktop automation, webcam object detection, and gesture-driven scrolling.

## Implemented capabilities

- **Voice commands:** Captures microphone audio with `SpeechRecognition` and uses Google's speech-recognition service through `recognize_google`.
- **Spoken responses:** Uses `edge-tts` with the `en-US-ChristopherNeural` voice and `pygame` to play generated audio.
- **Object detection:** Captures a webcam frame and runs YOLOv3 through OpenCV's DNN module using the repository's `yolov3.cfg`, `yolov3.weights`, and `coco.names` files.
- **Gesture scrolling:** Reads webcam frames, processes hand coordinates, and maps hand movement to scroll actions through the `mouse` and `keyboard` libraries.
- **Desktop tasks:** Routes recognized commands to browser, screenshot, email, and messaging actions.
- **Conversational responses:** The current `gpt4_free.py` uses the third-party `g4f` package with a GPTalk provider. This is not the official OpenAI API and depends on an external, unofficial provider.

## Repository structure

```text
.
├── main.py                  # Voice-command loop and task routing
├── run.py                   # Application entry point
├── head/
│   ├── listen.py            # Microphone input and speech recognition
│   └── speak.py             # Edge TTS output and audio playback
├── handcontrolling/
│   └── main.py              # Webcam hand-control loop
├── handprocessing.py        # Hand coordinate processing
├── scrollprocessing.py      # Gesture-to-scroll mapping
├── identify.py              # YOLOv3 object detection with OpenCV DNN
├── gpt4_free.py             # g4f conversational-response wrapper
├── requirements.txt         # Python dependencies
└── yolov3.* / coco.names    # Object-detection model assets
```

## Setup

The project uses a webcam and microphone. Some desktop automation commands are Windows-oriented (for example, the note-writing path opens `notepad.exe`).

1. Install Python and Git.
2. Clone the repository:

   ```bash
   git clone https://github.com/Aryan-shikarwar/Neo-Ai-Assistant.git
   cd Neo-Ai-Assistant
   ```

3. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   macOS / Linux:

   ```bash
   source .venv/bin/activate
   ```

4. Install the repository's dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Configure any email or messaging credentials using environment variables before enabling those actions. Do not commit credentials or API keys to Git.
6. Start the application:

   ```bash
   python run.py
   ```

## Important security and maintenance notes

- **Do not run this prototype on a machine containing sensitive data in its current form.** `main.py` extracts Python code from a conversational response and executes it using `exec()`. Replace this with a strict allowlist of application actions; never execute model-generated code directly.
- Move email addresses, phone numbers, tokens, and other credentials out of source files and into environment variables. Provide a `.env.example` containing placeholders only.
- Review and reduce `requirements.txt` to the packages actually imported by the project. The current dependency list is unusually large for the implemented feature set.
- Add automated tests for command routing, object-detection error handling, and gesture-state transitions.
- The current README and dependency setup should be treated as a prototype setup, not a validated production installation guide.

## License

See the repository's license file for the applicable license terms.
