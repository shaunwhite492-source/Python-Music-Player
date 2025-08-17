import pygame
import tkinter as tk
from tkinter import filedialog, ttk

# Initialize pygame mixer
pygame.mixer.init()

# Functions for music player
def load_music():
    global current_file
    current_file = filedialog.askopenfilename(filetypes=[("Audio Files", "*.mp3;*.wav")])
    if current_file:
        pygame.mixer.music.load(current_file)
        pygame.mixer.music.play(loops=0)
        play_button["text"] = "Pause"

def play_pause_music():
    if pygame.mixer.music.get_busy():
        pygame.mixer.music.pause()
        play_button["text"] = "Play"
    else:
        pygame.mixer.music.unpause()
        play_button["text"] = "Pause"

def stop_music():
    pygame.mixer.music.stop()
    play_button["text"] = "Play"

def set_volume(val):
    volume = float(val) / 100
    pygame.mixer.music.set_volume(volume)

# Create GUI
root = tk.Tk()
root.title("Music Player")

# Buttons and Volume Control
load_button = tk.Button(root, text="Load Music", command=load_music)
load_button.pack(pady=10)

play_button = tk.Button(root, text="Play", command=play_pause_music)
play_button.pack(pady=10)

stop_button = tk.Button(root, text="Stop", command=stop_music)
stop_button.pack(pady=10)

volume_label = tk.Label(root, text="Volume")
volume_label.pack(pady=5)

volume_slider = ttk.Scale(root, from_=0, to=100, orient='horizontal', command=set_volume)
volume_slider.set(50)  # Default volume
volume_slider.pack(pady=10)

# Run the GUI loop
root.mainloop()
