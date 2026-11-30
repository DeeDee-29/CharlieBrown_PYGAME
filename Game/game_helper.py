import pygame



TS = 64

def create_screen(x, y):
    pygame.display.set_caption("The Christmas Game")
    screen = pygame.display.set_mode((x * TS,y * TS))
    return screen

# def img(name, img_location):
#     name = pygame.image.load(img_location)
#     name = pygame.transform.rotozoom(name,0, 0.5)
#     return name

def create_snow_bg(x, y, r):
    background = pygame.Surface((TS * x, TS * y))
    snow = pygame.image.load(r"backgrund images\RTSobject_01.png")
    falling_snow = pygame.image.load(r"backgrund images\snowfall.png")
    ground_snow = pygame.image.load(r"backgrund images\topdownTile_30.png")
    vinal = pygame.image.load(r"songs\main_img.jpg")
    vinal = pygame.transform.rotozoom(vinal, 0, .15)
    for l in range(7):
        for val_y in range(-20, 10):
            for val_x in range(18):
                background.blit(snow, (val_x * TS,val_y * TS + l * 100))
    for val_y in range(-12,6):
        for val_x in range(18):
            background.blit(falling_snow, (val_x * TS,val_y * TS + r * 5))
    for val_y in range(6,10):
        for val_x in range(18):
            background.blit(ground_snow, (val_x * TS,val_y * TS)) #(location, size) <-4 part tuple
    background.blit(vinal, (10,10))
    return background

class Boss_bg:
    def __init__(self):
        self.background = pygame.Surface((TS*18,TS*10))
        self.bg_img = pygame.image.load(r"backgrund images\boss_bg.png")
        self.background.blit(self.bg_img, (0,0))
    def draw(self,screen):
        screen.blit(self.background,(0,0))
        
class Shop_bg:
    def __init__(self):
        self.background = pygame.Surface((TS*18,TS*10))
        self.bg_og_img = pygame.image.load(r"backgrund images\shop_background.jpg")
        self.bg_img = pygame.transform.rotozoom(self.bg_og_img, 0, 2.2)
        self.background.blit(self.bg_img, (0,0))
    def draw(self,screen):
        screen.blit(self.background,(0,0))