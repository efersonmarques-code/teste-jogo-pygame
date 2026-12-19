import pygame



janela = pygame.display.set_mode([960, 540])

pygame.display.set_caption("Meu Primeiro Jogo")

imagem = pygame.image.load("imagens/fundo.jpg").convert()


loop = True

while loop:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
             loop = False

    janela.blit(imagem, (0, 0))
    pygame.display.update()

