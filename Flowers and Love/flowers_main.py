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
        orange_flower = pygame.image.load("flowers_files/flowers_orange.png")
        pink_daisy = pygame.image.load("flowers_files/flowers_pink_daisy.png")
        white_red = pygame.image.load("flowers_files/flowers_white_with_red.png")
        white_daisy = pygame.image.load("flowers_files/flowers_white_daisy.png")
        white1 = pygame.image.load("flowers_files/flowers_white.png")

        running = True
        while running:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            screen.fill(BG_TAN)
            screen.blit(back_img, (58,66))
            screen.blit(white_daisy, (180,180))
            screen.blit(pygame.transform.scale_by(orange_flower, 1.2), (180,95))
            screen.blit(white1, (58,140))
            screen.blit(pygame.transform.scale_by(orange_flower, 1.1), (100, 160))
            screen.blit(pink_daisy, (220,140))
            #white_pink flower
            #pink flowers (both)
            screen.blit(white_red, (100, 225))
            #pink daisy
            # white-pink flower
            screen.blit(pygame.transform.rotate(pygame.transform.scale_by(white_red,1.1), -45), (225,135))
            screen.blit(pygame.transform.scale_by(pygame.transform.rotate(white1,120),1.1), (115, 110))

            # No longer needed:
            # screen.blit(front_img, (58,66))     #flowers will go under this when added? need to figure out how to layer :)

            pygame.display.flip()
            clock.tick(60)

        
    finally:
        pygame.quit()



if __name__=="__main__":
    main()
