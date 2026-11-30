import sys
import pygame

WIDTH = 540
HEIGHT = 600

BG_TAN = (250,231,215,1)        # r, g, b, a (darkness / blackness)
BLACK = (41,29,4)


def main():
    try:
        pygame.init()

        screen = pygame.display.set_mode((401, 512))
        pygame.display.set_caption("Flowers for Mine")
        clock = pygame.time.Clock()

        back_img = pygame.image.load("flowers_files/flower_bottom.png")
        front_img = pygame.image.load("flowers_files/flower_bouquet_front.png")

        running = True
        while running:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            screen.fill(BG_TAN)
            screen.blit(back_img, (58,66))
            screen.blit(front_img, (58,66))     #flowers will go under this when added? need to figure out how to layer :)

            pygame.display.flip()
            clock.tick(60)

        
    finally:
        pygame.quit()



if __name__=="__main__":
    main()
