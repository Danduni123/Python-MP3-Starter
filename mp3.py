from pathlib import Path

import pygame
import tkinter as tk
from PIL import Image, ImageTk


class Mp3Player:
    def __init__(self):
        self.folder = Path(__file__).resolve().parent
        self.songs = sorted(self.folder.glob("*.mp3"))
        self.covers = sorted(
            path
            for path in self.folder.iterdir()
            if path.suffix.lower() in {".jpg", ".jpeg", ".png"}
        )
        self.current_song = 0

    def play_current_song(self):
        if not self.songs:
            return

        song = self.songs[self.current_song]
        pygame.mixer.music.load(str(song))
        pygame.mixer.music.play()

    def get_cover(self):
        if not self.covers:
            return None

        return self.covers[self.current_song % len(self.covers)]

    def get_song_name(self):
        if not self.songs:
            return ""

        return self.songs[self.current_song].stem

    def play_previous(self):
        if not self.songs:
            return

        self.current_song = (self.current_song - 1) % len(self.songs)
        self.play_current_song()

    def play_next(self):
        if not self.songs:
            return

        self.current_song = (self.current_song + 1) % len(self.songs)
        self.play_current_song()


class Mp3PlayerApp:
    def __init__(self, player):
        self.player = player
        self.window = tk.Tk()
        self.window.title("MP3 Player")
        self.window.geometry("600x520")
        self.window.resizable(False, False)

        self.song_name = tk.Label(
            self.window,
            text=self.player.get_song_name(),
            font=("Arial", 16, "bold"),
        )
        self.song_name.pack(pady=(15, 10))

        self.cover_label = tk.Label(self.window)
        self.cover_label.pack(pady=10)

        self.cover_image = None

        tk.Button(
            self.window,
            text="Previous",
            command=self.play_previous,
            width=12,
            font=("Arial", 12),
        ).pack(side=tk.LEFT, padx=45, pady=20)

        tk.Button(
            self.window,
            text="Next",
            command=self.play_next,
            width=12,
            font=("Arial", 12),
        ).pack(side=tk.RIGHT, padx=45, pady=20)

        self.update_display()

    def update_display(self):
        self.song_name.config(text=self.player.get_song_name())
        cover_path = self.player.get_cover()

        if cover_path:
            image = Image.open(cover_path)
            image.thumbnail((380, 380))
            self.cover_image = ImageTk.PhotoImage(image)
            self.cover_label.config(image=self.cover_image)
        else:
            self.cover_image = None
            self.cover_label.config(image="")

    def play_previous(self):
        self.player.play_previous()
        self.update_display()

    def play_next(self):
        self.player.play_next()
        self.update_display()

    def run(self):
        self.window.mainloop()


def main():
    pygame.init()
    pygame.mixer.init()

    player = Mp3Player()
    if not player.songs:
        pygame.mixer.quit()
        pygame.quit()
        raise FileNotFoundError("No MP3 files were found.")

    player.play_current_song()

    app = Mp3PlayerApp(player)

    try:
        app.run()
    finally:
        pygame.mixer.quit()
        pygame.quit()


if __name__ == "__main__":
    main()