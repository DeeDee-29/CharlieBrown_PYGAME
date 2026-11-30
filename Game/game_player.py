import pygame
from math import cos, sin, atan2
import random
class Player(pygame.sprite.Sprite):
    
    def __init__(self, x, y, front, right, left):
        pygame.sprite.Sprite.__init__(self)
        self.front = front
        self.left = left
        self.right = right
        self.current_img = self.front
        self.gun_sound = pygame.mixer.Sound(r"songs\gunshot_sound.mp3")
        self.gun_sound.set_volume(.1)
        self.zoom = 1 #zoom of the player, maybe redundant -look into deleting
        self.scene = 0
        self.direction = 1 #player's orientation for the missile
        self.image = pygame.image.load(self.current_img) #character image
        self.rect = self.image.get_rect(center = (x,y)) # making rectangles so I know everythang ex. collisions and such
        #self.rect.center = (x,y) #location of my character
        self.speed = 12 #speed of my player
        self.missile_speed = 20
    
    def update(self,background,zoom=1,scene = 0, missile_group = None, bullet = "main bullet"):
        self.move()
        self.zoom = zoom
        self.scene = scene
        self.draw(background)
        self.shoot(self.scene,missile_group, bullet)
        for m in missile_group:
            m.update()
    
    def move(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a] and not (keys[pygame.K_RIGHT] or keys[pygame.K_d]):
            self.rect.x -= self.speed
            if self.current_img != self.left:
                self.current_img = self.left
                self.direction = -1
                self.image = pygame.image.load(self.current_img)
        if keys[pygame.K_RIGHT] or keys[pygame.K_d] and not (keys[pygame.K_LEFT] or keys[pygame.K_a]):
            self.rect.x += self.speed
            if self.current_img != self.right:
                self.direction = 1
                self.current_img = self.right
                self.image = pygame.image.load(self.current_img)
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += self.speed
        if self.rect.x > 1100:
            self.rect.x -=self.speed
        if self.rect.x < -36:
            self.rect.x +=self.speed
        if self.rect.y > 550:
            self.rect.y -=self.speed
        if self.rect.y < -15:
            self.rect.y +=self.speed
            
    def draw(self, background):
        self.new_image = pygame.transform.rotozoom(self.image, 0, self.zoom)
        background.blit(self.new_image, (self.rect.x, self.rect.y))
    
    def shoot(self,scene, missile_group, bullet):
        if scene == 2:
            if len(missile_group) < 1:
                keys = pygame.key.get_pressed()
                if keys[pygame.K_SPACE]:
                    new_missile = Missile(self.rect.x,self.rect.y,bullet,self.direction,self.missile_speed)
                    missile_group.add(new_missile)
                    self.gun_sound.play()
    
class Missile(pygame.sprite.Sprite):
    def __init__(self,x,y, bullet ,direction, missile_speed):
        pygame.sprite.Sprite.__init__(self)
        self.x = x + 2
        self.y = y + 50
        self.direction = direction
        self.bullet = bullet
        self.bullet_damage = 1
        self.old_image = pygame.image.load(r"assets\shotRed.png")
        self.rect = self.old_image.get_rect(center = (self.x,self.y))
        if self.bullet == "chicken bullet":
            self.old_image = pygame.image.load(r"assets\chicken_bullet.png")
            self.bullet_damage = 100
            self.rect.y -= 15
        if self.bullet == "reset":
            self.old_image = pygame.image.load(r"assets\shotRed.png")
            self.bullet_damage = 1
        self.bullet_speed = missile_speed
        if self.direction == 1:
            self.rect.x += 80
    def update(self):
        self.image = pygame.transform.rotozoom(self.old_image, self.direction * -90, 1)
        if self.bullet == "chicken bullet":
            self.image = pygame.transform.rotozoom(self.image, self.direction * 90, 1)
            if self.direction != 1:
                self.image = pygame.transform.flip(self.image, True, False)
        if self.rect.x > 1150 or self.rect.x < 0:
            self.kill()
        self.rect.x += self.bullet_speed * self.direction
        
class Peon(pygame.sprite.Sprite):
    def __init__(self, peon_health, peon_speed):
        pygame.sprite.Sprite.__init__(self)
        self.x = random.randint(-0,1) * 1400 - 200
        self.y = random.randint(0,640)
        self.health = peon_health
        self.dead = 0
        self.anime_val = 0
        self.speed = peon_speed
        self.attack = 0
        #maybe add self.angle_to_player
        self.walk_animation = [pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Walk\peon_walk1.png"),
                               pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Walk\peon_walk2.png"),
                               pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Walk\peon_walk3.png"),
                               pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Walk\peon_walk4.png"),
                               pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Walk\peon_walk5.png"),
                               pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Walk\peon_walk6.png"),
                               pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Walk\peon_walk7.png"),
                               pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Walk\peon_walk8.png")]
        self.death_animation = [pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Death\death1.png"),
                                pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Death\death2.png"),
                                pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Death\death3.png"),
                                pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Death\death4.png"),
                                pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Death\death5.png"),
                                pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Death\death6.png"),
                                pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Death\death7.png"),
                                pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Death\death8.png"),
                                pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Death\death9.png"),
                                pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Death\death10.png")]
        self.attack_animation = [pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Attack\A1.png"),
                                pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Attack\A2.png"),
                                pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Attack\A3.png"),
                                pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Attack\A4.png"),
                                pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Attack\A5.png"),
                                pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Attack\A6.png"),
                                pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Attack\A7.png"),
                                pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Attack\A8.png"),
                                pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Attack\A9.png"),
                                pygame.image.load(r"Characters\Bringer-Of-Death\Bringer-Of-Death\Individual Sprite\Attack\A10.png")]
        self.image = self.walk_animation[self.anime_val]
        self.rect = self.image.get_rect(center = (self.x,self.y))
        self.last_recorded_time = pygame.time.get_ticks()
        self.flip = False #to flip my character animation so it looks like he's walking towards me
        if self.x < 200:
            self.flip = True
    def update(self, player_rect_x, player_rect_y):
        #movement - need current x/y and player x/y <- import player x/y, then do the angle and add velocity as a vector xsin(theta), ysin(theta)
        self.delta_x = player_rect_x - self.rect.x
        self.delta_y = player_rect_y - self.rect.y
        self.angle_to_player = atan2(self.delta_y, self.delta_x) #angle of player with respect to enemy
        self.x += self.speed * cos(self.angle_to_player)
        self.y += self.speed * sin(self.angle_to_player)
        self.rect.center = (round(self.x), round(self.y))
        self.current_time = pygame.time.get_ticks()
        if self.health >= 1 and self.attack == 0:
            #pygame.transform.flip()
            if self.current_time > self.last_recorded_time + 75:
                self.image = pygame.transform.rotozoom(self.walk_animation[self.anime_val],0, 1.5)
                self.rect = self.image.get_rect(center = (round(self.x), round(self.y)))
                if self.delta_x > 0:
                    self.image = pygame.transform.flip(self.image, True, False) #flips only the x value
                self.last_recorded_time = self.current_time
                if self.anime_val == 7:
                    self.anime_val = 0
                else:
                    self.anime_val += 1
        if self.attack == 1:
            if self.current_time > self.last_recorded_time + 25:
                self.image = pygame.transform.rotozoom(self.attack_animation[self.anime_val],0, 1.5)
                if self.delta_x > 0:
                    self.image = pygame.transform.flip(self.image, True, False)
                self.last_recorded_time = self.current_time
                self.anime_val += 1
                if self.anime_val == 9:
                    self.attack = 0
                    self.anime_val = 0
        if self.health < 1:
            if self.current_time > self.last_recorded_time + 25:
                self.image = pygame.transform.rotozoom(self.death_animation[self.anime_val],0, 1.5)
                if self.delta_x > 0:
                    self.image = pygame.transform.flip(self.image, True, False)
                self.last_recorded_time = self.current_time
                self.anime_val += 1
                if self.anime_val == 9:
                    self.kill()
            
class Shop(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.og_image = pygame.image.load(r"Characters\Upgrade_booth.png")
        self.image = pygame.transform.rotozoom(self.og_image, 0, .1)
        self.rect = self.image.get_rect(center = (75,550)) #location of shop on screen

class Chicken_Bullet_Pic(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(r"assets\chicken_bullet.png")
        self.rect = self.image.get_rect(center = (150,350))

class Boogie_Bomb_Pic(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.og_image = pygame.image.load(r"assets\boogie_bomb.png")
        self.image = pygame.transform.rotozoom(self.og_image, 0, .35)
        self.rect = self.image.get_rect(center = (350,350))

class Sprite_Cranberry_Pic(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.og_image = pygame.image.load(r"assets\sprite_cranberry.png")
        self.image = pygame.transform.rotozoom(self.og_image, 0, .25)
        self.rect = self.image.get_rect(center = (550,350))
        
class Stationary_Bomb_Pic(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.og_image = pygame.image.load(r"assets\stationary_bomb.png")
        self.image = pygame.transform.rotozoom(self.og_image, 0, .25)
        self.rect = self.image.get_rect(center = (750,350))
        
class Shockwave_Pic(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.og_image = pygame.image.load(r"assets\shockwave.png")
        self.image = pygame.transform.rotozoom(self.og_image, 0, .07)
        self.rect = self.image.get_rect(center = (950,350))
        
class Shockwave(pygame.sprite.Sprite):
    def __init__(self,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.og_image = pygame.image.load(r"assets\shockwave.png")
        self.scale = .07
        self.max_scale = 1
        self.start_time = pygame.time.get_ticks()
        self.duration = 300
        self.x = x + 40
        self.y = y + 40
        self.image = pygame.transform.rotozoom(self.og_image, 0, self.scale)
        self.rect = self.image.get_rect(center = (self.x,self.y))
    def update(self):
        elapsed = pygame.time.get_ticks() - self.start_time
        progress = elapsed / self.duration
        if progress >= 1:
            self.kill()
        self.scale = 0.07 + (self.max_scale - 0.07) * progress
        self.image = pygame.transform.rotozoom(self.og_image, 0, self.scale)
        self.rect = self.image.get_rect(center = (self.x,self.y))

class Boogie_Bomb(pygame.sprite.Sprite):
    def __init__(self,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.x = x + 40
        self.y = y + 40
        self.og_image = pygame.image.load(r"assets\boogie_bomb.png")
        self.image = pygame.transform.rotozoom(self.og_image, 0, 4)
        self.rect = self.image.get_rect(center = (self.x,self.y))
        self.image.set_alpha(128)
        self.start_time = pygame.time.get_ticks()
    def update(self):
        total_ticks = pygame.time.get_ticks() - self.start_time
        if total_ticks > 300:
            self.kill()

class Stationary_Bomb(pygame.sprite.Sprite):
    def __init__(self,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.x = x
        self.y = y
        self.og_image = pygame.image.load(r"assets\stationary_bomb.png")
        self.image = pygame.transform.rotozoom(self.og_image, 0, .1)
        self.rect = self.image.get_rect(center = (self.x,self.y))
        self.start_time = pygame.time.get_ticks()
        self.kill_mode = 0
        self.start_time_set = 0 #couldn't figure out how else to have a new start time in my loop
    def update(self):
        if self.kill_mode == 1:
            if self.start_time_set == 0:
                self.start_time = pygame.time.get_ticks()
                self.start_time_set = 1
            self.image = pygame.image.load(r"assets\explosion.png")
            total_ticks = pygame.time.get_ticks() - self.start_time
            if total_ticks > 60:
                self.kill()