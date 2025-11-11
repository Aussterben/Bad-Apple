import cv2
import os
import time
import threading
import pygame


VIDEO_PATH = "bad_apple.mp4"
AUDIO_PATH = "bad_apple.mp3"
WIDTH = 80
ASCII_CHARS = "@%#*+=-:. "

def frame_to_ascii(frame, width):
    height = int(frame.shape[0] * width / frame.shape[1] / 2)
    frame = cv2.resize(frame, (width, height))
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    ascii_frame = "\n".join(
        "".join(ASCII_CHARS[int(pixel) * len(ASCII_CHARS) // 256] for pixel in row)
        for row in gray
    )
    return ascii_frame

def play_audio():
    pygame.mixer.init()
    pygame.mixer.music.load(AUDIO_PATH)
    pygame.mixer.music.play()

def play_video(path):
    cap = cv2.VideoCapture(path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30

    audio_thread = threading.Thread(target=play_audio)
    audio_thread.start()

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        ascii_frame = frame_to_ascii(frame, WIDTH)
        os.system("cls" if os.name == "nt" else "clear")
        print(ascii_frame)
        time.sleep(1 / fps)

    cap.release()
    pygame.mixer.music.stop()

if __name__ == "__main__":
    play_video(VIDEO_PATH)

