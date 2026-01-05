# modules/voice.py
import json
import pyaudio
import threading
import asyncio
import edge_tts
import pygame
import winsound
import pythoncom
import config
from vosk import Model, KaldiRecognizer

pygame.mixer.init()

def play_sound(type="ack"):
    try:
        if type == "ack": winsound.Beep(600, 100)
        elif type == "done": winsound.Beep(1000, 150)
    except: pass

def speak(text, ui_callback=None):
    print(f"🤖 AI: {text}")
    if ui_callback: ui_callback(f"AI: {text[:10]}...")
    def _run():
        pythoncom.CoInitialize()
        try:
            communicate = edge_tts.Communicate(text, config.VOICE_ROLE)
            asyncio.run(communicate.save("reply_temp.mp3"))
            if pygame.mixer.music.get_busy():
                pygame.mixer.music.stop()
                pygame.mixer.music.unload()
            pygame.mixer.music.load("reply_temp.mp3")
            pygame.mixer.music.play()
        except: pass
    threading.Thread(target=_run).start()

def listen_loop(callback):
    """
    callback: 当听到字时调用的函数
    """
    pythoncom.CoInitialize()
    vosk_model = Model(config.MODEL_PATH)
    p = pyaudio.PyAudio()
    stream = p.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=8000)
    stream.start_stream()
    rec = KaldiRecognizer(vosk_model, 16000)
    
    while True:
        data = stream.read(4000, exception_on_overflow=False)
        if len(data) == 0: break
        if rec.AcceptWaveform(data):
            res = json.loads(rec.Result())
            text = res['text'].replace(" ", "")
            if len(text) > 1:
                callback(text)