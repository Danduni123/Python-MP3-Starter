from pathlib import Path
import sys
import tkinter as tk

import pygame
from PIL import Image, ImageTk


folder = Path(sys.argv[0]).resolve().parent
songs = sorted(folder.glob("*.mp3"))
cover_files = sorted(
    file
    for file in folder.iterdir()
    if file.suffix.lower() in (".jpg", ".jpeg", ".png")
)
current_song = 0


def play_song():
    if not songs:
        return

    pygame.mixer.music.load(str(songs[current_song]))
    pygame.mixer.music.play()


def main():
    pygame.init()
    pygame.mixer.init()

    if not songs:
        pygame.quit()
        raise FileNotFoundError("No MP3 files were found.")

    play_song()

    window = tk.Tk()
    window.title("MP3 Player")
    window.geometry("600x520")
    window.resizable(False, False)

    title_label = tk.Label(
        window,
        text=songs[current_song].stem,
        font=("Arial", 16, "bold"),
    )
    title_label.pack(pady=(15, 10))

    cover_label = tk.Label(window)
    cover_label.pack(pady=10)
    paused = False

    def show_song():
        title_label.config(text=songs[current_song].stem)

        if cover_files:
            cover_file = cover_files[current_song % len(cover_files)]
            image = Image.open(cover_file)
            image.thumbnail((380, 380))

            photo = ImageTk.PhotoImage(image)
            cover_label.config(image=photo)
            cover_label.image = photo
        else:
            cover_label.config(image="")

    def previous_song():
        global current_song
        nonlocal paused

        current_song = (current_song - 1) % len(songs)
        play_song()
        paused = False
        pause_button.config(text="Pause")
        show_song()

    def next_song():
        global current_song
        nonlocal paused

        current_song = (current_song + 1) % len(songs)
        play_song()
        paused = False
        pause_button.config(text="Pause")
        show_song()

    def toggle_pause():
        nonlocal paused

        if paused:
            pygame.mixer.music.unpause()
            pause_button.config(text="Pause")
            paused = False
        else:
            pygame.mixer.music.pause()
            pause_button.config(text="Resume")
            paused = True

    controls = tk.Frame(window)
    controls.pack(side=tk.BOTTOM, pady=20)

    tk.Button(
        controls,
        text="Previous",
        command=previous_song,
        width=12,
        font=("Arial", 12),
    ).pack(side=tk.LEFT, padx=10)

    pause_button = tk.Button(
        controls,
        text="Pause",
        command=toggle_pause,
        width=12,
        font=("Arial", 12),
    )
    pause_button.pack(side=tk.LEFT, padx=10)

    tk.Button(
        controls,
        text="Next",
        command=next_song,
        width=12,
        font=("Arial", 12),
    ).pack(side=tk.LEFT, padx=10)

    show_song()

    try:
        window.mainloop()
    finally:
        pygame.mixer.quit()
        pygame.quit()


if __name__ == "__main__":
    main()
