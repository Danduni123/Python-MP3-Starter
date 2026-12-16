import os

import pygame

pygame.init()



def songs():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    pygame.mixer.music.load(os.path.join(script_dir, "song 1.mp3"))
    pygame.mixer.music.play()

def window():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    image_path = os.path.join(script_dir, "images (1).jpg")
    image = pygame.image.load(image_path)
    screen = pygame.display.set_mode(image.get_size())
    pygame.display.set_caption("Image Viewer")
    screen.blit(image, (0, 0))
    pygame.display.flip()

    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        clock.tick(30)

    pygame.quit()

    songs()
    window()