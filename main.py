import pygame



janela = pygame.display.set_mode([800, 600])

pygame.display.set_caption("Meu Primeiro Jogo")

loop = True

while loop:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
             loop = False

    pygame.display.update()

