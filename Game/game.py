"""Christmas Game"""
import pygame
from game_helper import create_screen, create_snow_bg, Boss_bg, Shop_bg
import characters
from game_player import Player, Peon, Shop, Stationary_Bomb, Shockwave, Boogie_Bomb, Chicken_Bullet_Pic, Boogie_Bomb_Pic, Sprite_Cranberry_Pic, Stationary_Bomb_Pic, Shockwave_Pic
from enemy_spawner import Enemy_Spawner
from portal import Portal
clock = pygame.time.Clock()

pygame.init()

pygame.mixer.music.load(r"songs\song_1.mp3")
pygame.mixer.music.play(-1)
sold_sound = pygame.mixer.Sound(r"songs\sold_sound.mp3")
boogie_sound = pygame.mixer.Sound(r"songs\boogie_sound.mp3")

screen = create_screen(18, 10)

#text_font = pygame.font.SysFont("Georgia", 40)
text_font = pygame.font.Font(r"assets\Mountains_of_Christmas\MountainsofChristmas-Regular.ttf", 60)
shop_text_font = pygame.font.Font(r"assets\Mountains_of_Christmas\MountainsofChristmas-Regular.ttf", 40)
italic_font = pygame.font.Font(r"assets\Mountains_of_Christmas\MountainsofChristmas-Regular.ttf", 25)
italic_font.set_italic(True)
def draw_text(text, font, text_col, x, y):
    img = font.render(text, True, text_col)
    screen.blit(img, (x, y))
counter = 0
speed = 2

running = 1
r = 0
scene = 1
current_game_score = 0
spawner = Enemy_Spawner()
peon_group = pygame.sprite.Group()
missile_group = pygame.sprite.Group()
shop_group = pygame.sprite.Group()
upgrade_shop = Shop()
shop_group.add(upgrade_shop)
bullet = "main_bullet"
chicken_bullet_pic = Chicken_Bullet_Pic()
boogie_bomb_pic = Boogie_Bomb_Pic()
sprite_cranberry_pic = Sprite_Cranberry_Pic()
stationary_bomb_pic = Stationary_Bomb_Pic()
boogie_group = pygame.sprite.Group()
stationary_bomb_group = pygame.sprite.Group()
shockwave_pic = Shockwave_Pic()
shockwave_group = pygame.sprite.Group()
buyable_assets = pygame.sprite.Group()
buyable_assets.add(chicken_bullet_pic, boogie_bomb_pic, sprite_cranberry_pic, stationary_bomb_pic, shockwave_pic)
peon_health = 1
difficulty = 1
portal = Portal(1050,550)
death_timer = 0
peon_speed = 3

charlie = Player(590,343, characters.charlie_front, characters.charlie_right, characters.charlie_left) # x location, y location, name -> change later to img maybe?
sally = Player(590,343, characters.sally_front, characters.sally_right, characters.sally_left)

price1,price2,price3,price4,price5 = "$50","$500","$1000","$5000","$10000"
boogie_bomb_owned, sprite_owned, bomb_owned, shockwave_owned = 0,0,0,0
shock_val = 0

"""making backgrounds for my scenes"""
scene2_bg = Boss_bg()
scene3_bg = Shop_bg()

while running:
        
    while scene == 1:
        r += 1
        if r > 12:
            r = 0
        background = create_snow_bg(18, 10, r)
        portal.update(background)
        charlie.update(background, zoom = 1, scene = 1, missile_group = missile_group, bullet = bullet)
        screen.blit(background,(0,0))
        draw_text("Holiday Defender", text_font, (214,0,28), 400, 120)
        shop_group.draw(screen)
        draw_text(f'wallet: ${current_game_score}', shop_text_font, (0,0,0), 10, 200)
        pygame.display.flip()
        if portal.img1_rect.collidepoint(charlie.rect.center): #collides a rect with a point!
            scene = 2
            charlie.rect.center = (800,500)
        events = pygame.event.get()
        if upgrade_shop.rect.collidepoint(charlie.rect.center):
            scene = 3
            charlie.rect.center = (800,500)
        for e in events:
            if e.type == 256:
                running = 0
                scene = -1
        clock.tick(60)
        fps = clock.get_fps()
        pygame.display.set_caption(f"{fps:0.1f}")
    while scene == 2:
        peon = Peon(peon_health, peon_speed)
        scene2_bg.draw(screen)
        spawner.update(enemy = peon, group = peon_group) #spawns my peons - the little gremlins mwahahaha
        missile_group.draw(screen)
        sally.update(screen,1, scene = 2, missile_group = missile_group, bullet = bullet) #screen, zooom, scene, missile_group
        peon_group.update(sally.rect.x,sally.rect.y)
        #all my interactions with the enemy - helps stay organized by keeping them all in one loop
        if death_timer == 1:
            current_time = pygame.time.get_ticks()
            if current_time - start_time >= 200:
                scene = 1
                death_timer = 0
                for peon in peon_group:
                    peon.kill() # despawns all enemies so we don't keep dying
        for peon in peon_group:
            if peon.rect.collidepoint(sally.rect.center):
                peon.attack = 1
                current_game_score = 0
                price1,price2,price3,price4,price5 = "$50","$500","$1000","$5000","$10000"
                bullet = "reset"
                sally.missile_speed = 12
                boogie_bomb_owned, sprite_owned, bomb_owned, shockwave_owned = 0,0,0,0
                if death_timer == 0:
                    start_time = pygame.time.get_ticks()
                    death_timer = 1
                peon_speed = 3
                peon_health = 3
                #make this take a second before changing to scene one
            for missile in missile_group:
                if missile.rect.colliderect(peon.rect):
                    peon.health -= missile.bullet_damage
                    missile.kill()
                    current_game_score += 1
            for shockwave in shockwave_group:
                if shockwave.rect.colliderect(peon.rect):
                    peon.health -= 50
                    current_game_score += 50
            for boogie_bomb in boogie_group:
                if boogie_bomb.rect.colliderect(peon.rect):
                    peon.speed = 0
            for bomb in stationary_bomb_group:
                if bomb.rect.colliderect(peon.rect):
                    peon.health -= 500
                    current_game_score += 500
                    bomb.kill_mode = 1
        peon_group.draw(screen) #drawing my peon group to my background
        draw_text("Main Menu", italic_font, (255,255,255), 1000, 20)
        draw_text(f'wallet: ${current_game_score}', shop_text_font, (0,0,0), 10, 10)
        draw_text("Increase Difficulty", shop_text_font, (79, 11, 12), 450, 10)
        
        boogie_group.update()
        boogie_group.draw(screen)
        shockwave_group.update()
        shockwave_group.draw(screen)
        stationary_bomb_group.update()
        stationary_bomb_group.draw(screen)
        
        pygame.display.flip()
        clock.tick(60)
        events = pygame.event.get()
        for e in events:
            if e.type == 256:
                scene = -1
                running = 0
            if e.type == pygame.KEYDOWN:
                    
                if e.key == pygame.K_1 and boogie_bomb_owned == 1:
                    boogie_sound.play()
                    boogie_group.add(Boogie_Bomb(sally.rect.x, sally.rect.y))
                    
                if e.key == pygame.K_2 and bomb_owned == 1:
                    stationary_bomb_group.add(Stationary_Bomb(sally.rect.x, sally.rect.y))
                
                if e.key == pygame.K_3 and shockwave_owned == 1:
                    shockwave_group.add(Shockwave(sally.rect.x, sally.rect.y))
                    
            if e.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                print(f"{mouse_x}, {mouse_y}")
                if 990 < mouse_x < 1120 and 20 < mouse_y< 50:
                    scene = 1
                    for peon in peon_group:
                        peon.kill()
                if 445 < mouse_x < 700 and 15 < mouse_y< 60:
                    print('diffiuclty increased')
                    difficulty += 1
                    peon_health = 50 * difficulty
                    peon_speed += 1
        fps = clock.get_fps()
        pygame.display.set_caption(f"{fps:0.1f}")
    while scene == 3:
        #here's my wooden background!
        scene3_bg.draw(screen)
        
        #this is all the top text and images in the shop
        #the reason I used price as a variable was so that I could change it's name in the shop once the item has been purchased!
        draw_text("Main Menu", italic_font, (255,255,255), 1000, 20)
        draw_text("Shockwave", shop_text_font, (255, 253, 208), shockwave_pic.rect.x - 26, shockwave_pic.rect.y - 75)
        draw_text("Big Bomb", shop_text_font, (255, 253, 208), stationary_bomb_pic.rect.x - 28, stationary_bomb_pic.rect.y - 70)
        draw_text("Sprite", shop_text_font, (255, 253, 208), sprite_cranberry_pic.rect.x - 15, sprite_cranberry_pic.rect.y - 70)
        draw_text("Boogie Bomb", shop_text_font, (255, 253, 208), boogie_bomb_pic.rect.x - 40, boogie_bomb_pic.rect.y - 70)
        draw_text("Chicken", shop_text_font, (255, 253, 208), chicken_bullet_pic.rect.x - 10, chicken_bullet_pic.rect.y - 90)
        draw_text(price1, shop_text_font, (255, 253, 208), chicken_bullet_pic.rect.x + 20, chicken_bullet_pic.rect.y + 50)
        draw_text(price2, shop_text_font, (255, 253, 208), boogie_bomb_pic.rect.x + 15, boogie_bomb_pic.rect.y + 75)
        draw_text(price3, shop_text_font, (255, 253, 208), sprite_cranberry_pic.rect.x, sprite_cranberry_pic.rect.y + 75)
        draw_text(price4, shop_text_font, (255, 253, 208), stationary_bomb_pic.rect.x + 5, stationary_bomb_pic.rect.y + 75)
        draw_text(price5, shop_text_font, (255, 253, 208), shockwave_pic.rect.x + 20, shockwave_pic.rect.y + 75)
        draw_text(f'wallet: ${current_game_score}', shop_text_font, (255, 253, 208), 10, 10)
        
        #super cool non-static text
        if counter <= speed * len("Welcome to the shop, click any item to buy!"):
            counter += 1
        snip = text_font.render("Welcome to the shop, click any item to buy!"[0:counter//speed], True, 'white')
        screen.blit(snip, (100,100))
        
        buyable_assets.draw(screen)
        #flipping the screen - and some more basic stuff
        pygame.display.flip()
        events = pygame.event.get()
        for e in events:
            if e.type == 256:
                scene = -1
                running = 0
            if e.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                print(f"{mouse_x}, {mouse_y}")
                if 990 < mouse_x < 1120 and 20 < mouse_y< 50:
                    scene = 1
                    counter = 0
                    #everything here is for my weapons, basically if I click in a certain area, it will add the weapon to the game (maybe if I did a future project)
                if 100 < mouse_x < 200 and 330 < mouse_y< 370 and current_game_score >= 50 and bullet != "chicken bullet":
                    print('chicken')
                    bullet = "chicken bullet"
                    price1 = "sold!"
                    current_game_score -= 50
                    sold_sound.play()
                if 320 < mouse_x < 380 and 320 < mouse_y< 380 and current_game_score >= 500 and boogie_bomb_owned == 0:
                    print('boogie bomb')
                    boogie_bomb_owned = 1
                    price2 = "sold!"
                    current_game_score -= 500
                    sold_sound.play()
                if 520 < mouse_x < 580 and 310 < mouse_y< 390 and current_game_score >= 1000 and sprite_owned == 0:
                    print('sprite')
                    sprite_owned = 1
                    sally.missile_speed = 80
                    price3 = "sold!"
                    current_game_score -= 1000
                    sold_sound.play()
                if 715 < mouse_x < 790 and 310 < mouse_y< 385 and current_game_score >= 5000 and bomb_owned == 0:
                    print('big bomb')
                    bomb_owned = 1
                    price4 = "sold!"
                    current_game_score -= 5000
                    sold_sound.play()
                if 795 < mouse_x < 990 and 310 < mouse_y< 385 and current_game_score >= 10000 and shockwave_owned == 0:
                    print('shockwave')
                    shockwave_owned = 1
                    price5 = "sold!"
                    current_game_score -= 10000
                    sold_sound.play()
        clock.tick(60)

with open('highscore.txt', 'r') as fileobject:
    contents = int(fileobject.read())
    print(f"last high score: {contents}")
    if current_game_score > contents:
        with open('highscore.txt', 'w') as fileobject:
            fileobject.write(f"{current_game_score}")
            print(f"new high score: {current_game_score}")

pygame.quit()

"""

#How to play

1) Clone this repository
2) Install 'pygame-ce' with 'pip-install pygame-ce'
3) Run game.py

"""