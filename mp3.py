import pygame


numpass, numfail = pygame.init()
print("Number of modules initialized successfully:", numpass)


def window():
    screen = pygame.display.set_mode((600, 400))
    pygame.display.set_caption("Music")

    icon = pygame.image.load("images (1).jpg").convert_alpha()
    pygame.display.set_icon(icon)

    image = pygame.image.load("images (1).jpg").convert()
    image = pygame.transform.scale(image, (600, 400))

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.blit(image, (0, 0))
        pygame.display.flip()

    pygame.quit()


window()