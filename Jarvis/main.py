# import speech_recognition as sr

# r = sr.Recognizer()

# print("Available microphones:")
# for i, name in enumerate(sr.Microphone.list_microphone_names()):
#     print(i, name)

# with sr.Microphone() as source:
#     print("Say something...")
#     audio = r.listen(source, timeout=5)

# print("Captured audio length:", len(audio.frame_data))

import speech_recognition as sr
import webbrowser
import pyttsx3
import time

r = sr.Recognizer()
r.energy_threshold = 10          # very low for headset mics
r.dynamic_energy_threshold = False

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()
    time.sleep(0.3)   # allow audio device to settle

def processCommand(c):
    print(c)

if __name__ == "__main__":
    speak("Initializing Jarvis")

    # ✅ calibrate ambient noise ONCE
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)

    while True:
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source,phrase_time_limit=2)

            print("Recognizing...")
            word = r.recognize_google(audio)
            print(word)

            if word.lower() == "jarvis":
                speak("Yes Sanchit")

                with sr.Microphone() as source:
                    print("Listening for command...")
                    audio = r.listen(source, timeout=5)

                    command = r.recognize_google(audio)
                    processCommand(command)

        except sr.WaitTimeoutError:
            # ✅ this is NORMAL — just listen again
            continue

        except sr.UnknownValueError:
            print("Could not understand audio")

        except sr.RequestError as e:
            print(f"Network error: {e}")

        except Exception as e:
            print("Unexpected error:", e)

