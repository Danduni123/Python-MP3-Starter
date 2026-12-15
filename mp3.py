import pygame
pygame.init()



def songs():
    pygame.mixer.music.load("song 1.mp3")
    pygame.mixer.music.play()
songs()
# def window():
#     screen = pygame.display.set_mode((600, 400))
#     pygame.display.set_caption("Music")
#     icon = pygame.image.load("images (1).jpg")
#     pygame.display.set_icon(icon)

#     screen.fill((222, 222, 222))
#     pygame.display.flip()

#     running = True
#     while running:
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 running = False

#     pygame.quit()


# pygame.init()

#window()