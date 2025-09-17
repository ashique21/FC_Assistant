import os
import pvporcupine
import pyaudio
import struct
import speech_recognition as sr
import pyttsx3
import openai
import weather
import config
import time
import threading
import fc_ui
import random
import sounddevice as sd


sd.default.device = (1, 6)  


client = openai.OpenAI(api_key=config.OPENAI_API_KEY)


engine = pyttsx3.init()
engine.setProperty("rate", 170)


chat_history = [{"role": "system", "content": "You are an AI assistant named FC Assistant."}]


exit_replies = [
    "Alright, take care! If you ever need me, just call. Have a great day!",
    "See you later! Don't miss me too much.",
    "Goodbye for now! Stay awesome and keep chasing your dreams!",
    "Shutting down... but I'll always be here when you need me!",
    "Bye! Have a wonderful day ahead!"
]


greeting_replies = [
    "I'm fine, thank you! How about you?",
    "I'm doing great! Thanks for asking!",
    "I'm good! Hope you're having a great day!"
]

def speak(text):
    """Convert text to speech and ensure full playback."""
    if not text:
        return  

    fc_ui.update_ui(False, text)  
    engine.setProperty("volume", 0.8)  

    
    sentences = text.split(". ")  
    for sentence in sentences:
        if sentence.strip():
            print(f"Speaking: {sentence}")  
            engine.say(sentence)
            engine.runAndWait()  
            time.sleep(0.2)  

def listen(timeout=5):
    """Capture voice input and return recognized text within a timeout."""
    recognizer = sr.Recognizer()
    with sr.Microphone(device_index=1) as source:  
        print("Listening...")
        fc_ui.update_ui(True, "Listening...")
        recognizer.adjust_for_ambient_noise(source)
        try:
            audio = recognizer.listen(source, timeout=timeout)
        except sr.WaitTimeoutError:
            return None

    try:
        print("Recognizing...")
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        return text.lower()
    except sr.UnknownValueError:
        print("Could not understand audio.")
        return None
    except sr.RequestError:
        print("Speech Recognition API unavailable.")
        return None

def get_ai_response(prompt):
    """Get AI response with memory, weather support, and full sentences."""
    global chat_history

    
    fc_ui.update_ui(False, "")

   
    greetings = ["how are you", "how do you do", "what's up", "how's it going", "how r u"]
    for greet in greetings:
        if greet in prompt:
            reply = random.choice(greeting_replies)
            fc_ui.update_ui(False, reply)
            return reply  

    
    if any(word in prompt for word in ["stop", "exit", "bye"]):
        exit_reply = random.choice(exit_replies)
        fc_ui.update_ui(False, exit_reply)
        speak(exit_reply)
        os._exit(0)

    
    if "weather" in prompt or "temperature" in prompt:
        words = prompt.split()
        city = words[-1] if len(words) > 1 else "Calicut" 
        return weather.get_weather(city)

    
    chat_history.append({"role": "user", "content": prompt})
    chat_history = chat_history[-10:]  

    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=chat_history,
        max_tokens=100,  
        stop=["\n"]  
    )
    reply = response.choices[0].message.content.strip()
    chat_history.append({"role": "assistant", "content": reply})

    fc_ui.update_ui(False, reply)  
    return reply  

def detect_hotword():
    """Detect the wake word using Porcupine."""
    porcupine = pvporcupine.create(
        access_key=config.PICOVOICE_ACCESS_KEY,
        keyword_paths=["Hey-FC.ppn"]
    )
    pa = pyaudio.PyAudio()
    audio_stream = pa.open(
        rate=porcupine.sample_rate,
        channels=1,
        format=pyaudio.paInt16,
        input=True,
        input_device_index=1,  
        frames_per_buffer=porcupine.frame_length
    )

    print("Listening for 'Hey FC'...")

    while True:
        pcm = audio_stream.read(porcupine.frame_length, exception_on_overflow=False)
        pcm = struct.unpack_from("h" * porcupine.frame_length, pcm)
        keyword_index = porcupine.process(pcm)
        if keyword_index >= 0:
            print("Wake word detected!")
            speak("Hi there. How can I help you today?")
            return True

def conversation_mode():
    """Engage in conversation mode for 15 seconds after a response."""
    last_interaction = time.time()
    while True:
        elapsed_time = time.time() - last_interaction
        if elapsed_time > 15:
            speak("Call me again if you need anything!")
            return
        command = listen(timeout=8)
        if command:
            response = get_ai_response(command)
            print("FC Assistant:", response)
            speak(response)  
            last_interaction = time.time()

def main():
    """Main loop: Wait for wake word, then engage in conversation."""
    while True:
        if detect_hotword():
            command = listen()
            if command:
                response = get_ai_response(command)
                print("FC Assistant:", response)
                speak(response) 
                conversation_mode()

# Start UI in a separate thread
threading.Thread(target=fc_ui.run_ui, daemon=True).start()

if __name__ == "__main__":
    main()
