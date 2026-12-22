from pathlib import Path
import sys
import tkinter as tk

import pygame
from PIL import Image, ImageTk


script_path = Path(sys.argv[0]).resolve()
music_folder = script_path.parent
songs = sorted(music_folder.glob("*.mp3"))
cover_files = sorted(
    file
    for file in music_folder.iterdir()
    if file.suffix.lower() in (".jpg", ".jpeg", ".png")
)
current_song = 0


def play_current_song():
    if not songs:
        return

    song = songs[current_song]
    pygame.mixer.music.load(str(song))
    pygame.mixer.music.play()


def main():
    pygame.init()
    pygame.mixer.init()

    if not songs:
        pygame.mixer.quit()
        pygame.quit()
        raise FileNotFoundError("No MP3 files were found.")

    play_current_song()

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
    is_paused = False

    def show_current_song():
        title_label.config(text=songs[current_song].stem)

        if cover_files:
            cover_file = cover_files[current_song % len(cover_files)]
            image = Image.open(cover_file)
            image.thumbnail((380, 380))

            new_cover = ImageTk.PhotoImage(image)
            cover_label.config(image=new_cover)
            cover_label.image = new_cover
        else:
            cover_label.config(image="")

    def previous_song():
        nonlocal is_paused
        global current_song
        current_song = (current_song - 1) % len(songs)
        play_current_song()
        is_paused = False
        pause_button.config(text="Pause")
        show_current_song()

    def next_song():
        nonlocal is_paused
        global current_song
        current_song = (current_song + 1) % len(songs)
        play_current_song()
        is_paused = False
        pause_button.config(text="Pause")
        show_current_song()

    def toggle_pause():
        nonlocal is_paused
        if is_paused:
            pygame.mixer.music.unpause()
            pause_button.config(text="Pause")
            is_paused = False
        else:
            pygame.mixer.music.pause()
            pause_button.config(text="Resume")
            is_paused = True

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

    show_current_song()

    try:
        window.mainloop()
    finally:
        pygame.mixer.quit()
        pygame.quit()


main()