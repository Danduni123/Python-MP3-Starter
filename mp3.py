import pygame
pygame.init()

import pygame

(numpass,numfail) = pygame.init()

print('Number of modules initialized successfully:',
      numpass)

def window():
    screen = pygame.display.set_mode((600, 400))
    running  = True

    while running:  
  
        for event in pygame.event.get():  
            if event.type == pygame.QUIT:  
                running = False
window()

def size_window():
    import pygame
    pygame.init()
    screen = pygame.display.set_mode()
    x, y = screen.get_size()
    pygame.display.quit()
    print(x, y)
size_window()

def color():
    import pygame
    pygame.init()
    while True:
        surface = pygame.display.set_mode((400, 300))
        color = (111, 222, 121)
        surface.fill(color)
        pygame.display.flip()
color()