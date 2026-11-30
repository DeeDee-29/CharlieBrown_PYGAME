import pygame

class Portal:
    
    def __init__(self,x,y):
        self.image = pygame.image.load(r"backgrund images\pattern_072.png") #character image
        self.x = x
        self.y = y
        self.angle = 15
    
    def update(self, screen):
        self.img1 = pygame.transform.rotozoom(self.image, self.angle, .25)
        self.img1_rect = self.img1.get_rect(center = (self.x,self.y))
        self.img2 = pygame.transform.rotozoom(self.image, self.angle + 45, .25)
        self.img2_rect = self.img2.get_rect(center = (self.x,self.y))
#         self.img3 = pygame.transform.rotozoom(self.image, self.angle + 30, .25)
#         self.img3_rect = self.img3.get_rect(center = (self.x,self.y))
#         self.img4 = pygame.transform.rotozoom(self.image, self.angle + 45, .25)
#         self.img4_rect = self.img4.get_rect(center = (self.x,self.y))
#         self.img5 = pygame.transform.rotozoom(self.image, self.angle + 60, .25)
#         self.img5_rect = self.img5.get_rect(center = (self.x,self.y))
#         self.img6 = pygame.transform.rotozoom(self.image, self.angle + 75, .25)
#         self.img6_rect = self.img6.get_rect(center = (self.x,self.y))
        screen.blit(self.img1, self.img1_rect)
        screen.blit(self.img2, self.img2_rect)
#         screen.blit(self.img3, self.img3_rect)
#         screen.blit(self.img4, self.img4_rect)
#         screen.blit(self.img5, self.img5_rect)
#         screen.blit(self.img6, self.img6_rect)
        self.angle += 10