import cv2
from PIL import Image

email_addresses = {
    "myself": "YOUR_EMAIL",
}

phone_numbers = {
    "myself": "YOUR_WHATSAPP_NUMBER",
}


def run():
    import pygame
    import pyautogui
    import pywhatkit
    import speech_recognition as sr
    import subprocess
    from datetime import datetime
    from head.listen import take_command
    from head.speak import speak
    from functions.emailsender import send_email
    from handcontrolling.main import hand_controlling

    sleep_mode = False
    speak("Hello, I am Neo. How can I help you today?")

    while True:
        query = take_command().lower().strip()
        if not query:
            continue
        print("\nYou: " + query)

        if query in {"hello", "hi", "hey"}:
            speak("Hello! How can I assist you today?")

        elif "write a note" in query or "take a note" in query or "take note" in query:
            write_note()

        elif any(term in query for term in ("take picture", "take pictures", "click picture", "click pictures")):
            speak("Taking picture. Smile please.")
            take_picture()
            speak("Picture saved. Would you like to view it?")
            if "yes" in take_command().lower():
                open_image()

        elif "weather" in query or "temperature" in query:
            from weather import weather, get_ip_location
            location = get_ip_location()
            current_weather = weather(location)
            print(f"{location}: {current_weather}")
            speak(f"The current temperature in {location} is {current_weather}")

        elif "show picture" in query or "show image" in query or "show pictures" in query:
            try:
                open_image()
            except (FileNotFoundError, OSError):
                speak("No saved picture is available.")

        elif query.startswith("play "):
            song_name = query.removeprefix("play").strip()
            if song_name:
                speak(f"Opening {song_name} on YouTube.")
                pywhatkit.playonyt(song_name)

        elif "switch tab" in query:
            pyautogui.hotkey("ctrl", "tab")

        elif "close tab" in query:
            pyautogui.hotkey("ctrl", "w")

        elif query == "close window":
            pyautogui.hotkey("alt", "f4")

        elif query == "time" or "what time" in query:
            speak(f"The current time is {datetime.now().strftime('%I:%M %p')}")

        elif query == "date" or "what is the date" in query:
            speak(f"Today's date is {datetime.now().strftime('%d %B, %Y')}")

        elif query == "sleep":
            speak("Okay. Say wake up when you need me.")
            sleep_mode = True

        elif query in {"good bye", "bye bye", "goodbye", "bye"}:
            speak("Have a good day.")
            break

        elif "send whatsapp message" in query or "send whatsapp" in query or "whatsapp message" in query:
            speak("WhatsApp messaging is not configured in this prototype.")

        elif "write an email" in query or "compose an email" in query or "send an email" in query:
            speak("Email sending is not configured until valid credentials are provided securely.")

        elif "identify the object" in query or "what is this" in query or query == "identify":
            speak("Object identification is starting.")
            from identify import detect_object_from_image
            cap = cv2.VideoCapture(0)
            try:
                if not cap.isOpened():
                    speak("Camera is unavailable.")
                    continue
                ret, frame = cap.read()
                if not ret:
                    speak("Could not capture a camera frame.")
                    continue
                image_path = "captured_image.jpg"
                cv2.imwrite(image_path, frame)
            finally:
                cap.release()
            detected_item = detect_object_from_image(image_path)
            speak(f"Detected object: {detected_item}" if detected_item else "No object detected.")

        elif "scroll using hands" in query or query == "scroll":
            speak("Starting hand-control scrolling.")
            hand_controlling()

        elif query in {"take screenshot", "screenshot", "screen shot"}:
            screenshot = pyautogui.screenshot()
            screenshot.save("screenshot.png")
            speak("Screenshot saved.")

        elif "show screenshot" in query or query == "showscreenshot":
            try:
                Image.open("screenshot.png").show()
            except (FileNotFoundError, OSError):
                speak("No screenshot is available.")

        else:
            # Model output is treated as untrusted text. Never execute generated code.
            from gpt4_free import GPT
            print("user: " + query)
            try:
                response = GPT(query)
                speak(response or "I could not get a response right now.")
            except Exception:
                speak("The response service is unavailable right now.")

        while sleep_mode:
            follow_up = take_command().lower().strip()
            if "wake up" in follow_up or "neo" in follow_up:
                speak("I am listening. How can I help?")
                sleep_mode = False
            elif follow_up in {"good bye", "goodbye", "bye"}:
                speak("Have a good day.")
                return


def get_email_address_by_name(name):
    return email_addresses.get(name)


def get_phone_num_by_name(name):
    return phone_numbers.get(name)


def write_note():
    import speech_recognition as sr
    from head.speak import speak

    speak("What would you like to write in the note?")
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        try:
            audio = recognizer.listen(source, timeout=5)
            note_content = recognizer.recognize_google(audio)
        except sr.UnknownValueError:
            speak("Sorry, I could not understand.")
            return
        except sr.RequestError:
            speak("Speech recognition is unavailable.")
            return

    note_filename = "note.txt"
    with open(note_filename, "w", encoding="utf-8") as note_file:
        note_file.write(note_content + "\n")
    speak("Note saved.")


def take_picture(file_path="captured_image.jpg"):
    cap = cv2.VideoCapture(0)
    try:
        if not cap.isOpened():
            raise RuntimeError("Camera is unavailable.")
        ret, frame = cap.read()
        if not ret:
            raise RuntimeError("Could not capture a camera frame.")
        if not cv2.imwrite(file_path, frame):
            raise RuntimeError("Could not save the captured image.")
    finally:
        cap.release()


def open_image(file_path="captured_image.jpg"):
    with Image.open(file_path) as image:
        image.show()


if __name__ == "__main__":
    run()
