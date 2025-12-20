import pygame

pygame.init()
window=pygame.display.set_mode((500,500))
pygame.display.set_caption("My first game screen")
background_pic=pygame.transform.scale(pygame.image.load("car.jpeg").convert(),(500,500))

while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            exit()
    window.blit(background_pic,(0,0))
    pygame.display.flip()
