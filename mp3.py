import pygame
import PIL
import tkinter as tk
from PIL import Image
pygame.init()

def window():
    im = Image.open("test.jpg")
    root = tk.Tk()
    root.title("Button Example")
    root.geometry("600x400")

    button = tk.Button(root, text="Previous")
    button.pack(side=tk.LEFT, padx=10, pady=20)

    button = tk.Button(root, text="Next")
    button.pack(side=tk.LEFT, padx=10, pady=20)


def songs():
    pygame.mixer.music.load("song 1.mp3")
    window()
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(1)
songs()



