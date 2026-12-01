import pygame 
import math

WIDTH = 1280
HIGHT = 720

TILE = 40 

COL = WIDTH // TILE
ROW = HIGHT // TILE
print(COL, ROW)
# 32X18



walls = []

bullets = []



summer_level = [
    "################################",
    "#..............................#",
    "#..............................#",
    "#....####..............####....#",
    "#....#....................#....#",
    "#....#....................#....#",
    "#....#........####........#....#",
    "#..............................#",
    "#........##..........##........#",
    "#........##..........##........#",
    "#..............................#",
    "#....#........####........#....#",
    "#....#....................#....#",
    "#....#....................#....#",
    "#....####..............####....#",
    "#..............................#",
    "#..............................#",
    "################################",
]

winter_level = [
    "################################",
    "#..............................#",
    "#..............................#",
    "#....##....##......##......##..#",
    "#....##....##......##......##..#",
    "#..............................#",
    "#..............................#",
    "#..............................#",
    "#....##....##......##......##..#",
    "#....##....##......##......##..#",
    "#..............................#",
    "#..............................#",
    "#..............................#",
    "#....##....##......##......##..#",
    "#....##....##......##......##..#",
    "#..............................#",
    "#..............................#",
    "################################",
]


fall_level = [
    "################################",
    "#..............##..............#",
    "#..............##..............#",
    "#..............##..............#",
    "#....########..##..####....###.#",
    "#..............................#",
    "#..............................#",
    "#..............................#",
    "#........##############........#",
    "#........##############........#",
    "#..............................#",
    "#..............................#",
    "#..............................#",
    "#....########..##..########....#",
    "#..............##..............#",
    "#..............##..............#",
    "#..............##..............#",
    "################################",
]


spring_level = [
    "################################",
    "#..............................#",
    "#..............................#",
    "#.....#####..........##....##..#",
    "#.....#####..........##....##..#",
    "#.....##...................##..#",
    "#.....##......####.........##..#",
    "#..............................#",
    "#...........##....##...........#",
    "#...........##....##...........#",
    "#..............................#",
    "#.....##......####.........##..#",
    "#.....##...................##..#",
    "#.....#####..........#####.##..#",
    "#.....#####..........#####.##..#",
    "#..............................#",
    "#..............................#",
    "################################",
]
# {} creata a dixtion so the name of stuff in a list is whatever text name you give it
levels = {

    "summer": summer_level,
    "winter": winter_level,
    "fall": fall_level,
    "spring": spring_level


}

screen = pygame.display.set_mode((WIDTH, HIGHT))
pygame.display.set_caption("code app")

wall_image = pygame.image.load("walls/wallSummer.png").convert()
wall_image = pygame.transform.scale(wall_image, (TILE, TILE))


files = {
    "summer": ("maps/beach_background.png", "walls/wallSummer.png"),
    "winter": ("maps/winter_background.png", "walls/wallWinter.png"),
    "fall": ("maps/fall_background.png", "walls/wallFall.png"),
    "spring": ("maps/spring_background.png", "walls/wallSpring.png")
    
}

backgrounds = {}

wall_images = {}
# gets the amount of names and the names the two diffrent sides for varibales
for season, (background_file, wall_file) in files.items():
    backgrounds[season] = pygame.image.load(background_file).convert() # gets and stores the bg image to backgrounds
    image = pygame.image.load(wall_file) # gets the wall image from the file
    wall_images[season] = pygame.transform.scale(image, (TILE, TILE)) # makes it right size and saves it to wall_images

bullet_files = {
    "summer": ("bullets/bullet_summer.png"),
    "winter": ("bullets/bullet_winter.png"),
    "fall": ("bullets/bullet_autumn.png"),
    "spring": ("bullets/bullet_spring.png")
}
bullet_images = {}

for season, (bullet_file) in bullet_files.items():
    bullet_image = pygame.image.load(bullet_file)
    bullet_images[season] = pygame.transform.scale(bullet_image, (20, 20)).convert_alpha()







menu_background = pygame.image.load("UI_images/menu_background.png").convert()
menu_background = pygame.transform.scale(menu_background, (WIDTH, HIGHT))



button_fall = pygame.image.load("UI_images/button_fall.png").convert()
button_fall_locked = pygame.image.load("UI_images/button_fall_locked.png").convert()

button_spring = pygame.image.load("UI_images/button_spring.png").convert()
button_spring_locked = pygame.image.load("UI_images/button_spring_locked.png").convert()

button_summer = pygame.image.load("UI_images/button_summer.png").convert()

button_winter = pygame.image.load("UI_images/button_winter.png").convert()
button_winter_locked = pygame.image.load("UI_images/button_winter_locked.png").convert()

level_enemys = {
    "summer": [(1000, 200)],
    "winter": [(1000, 200), (1000, 400)],
    "fall": [(1000,200), (1000, 400), (1000, 600)],
    "spring": [(1000,200), (1000, 400), (1000, 600), (1000, 640)]

}
def loadLevel(season):
    walls.clear()
    bullets.clear()
    enemys.clear()

    
    for x, y in level_enemys[season]:
        enemy = Enemy(x, y, enemy_images[season][current_round])
        enemy.weapon.damage = 10 * 2 ** current_round
        enemy.weapon.speed = 10 / (1 + current_round)
        enemy.weapon.reach = 300 * (1 + current_round)
        enemy.max_health = 50 + 25 * current_round
        enemy.health = enemy.max_health
        
        enemys.append(enemy)


    for row_number, row in enumerate(levels[season]):
        # this checks if a character in that level is something
        for col_number, char in enumerate(row):
            if char == "#":
                wall = pygame.Rect(col_number * TILE, row_number * TILE, TILE, TILE) # takes cordinets and give them form
                walls.append(wall)
                


# makes a variable of the key you press kinda

class Player_model():
    def __init__(self, x, y):
        self.image = pygame.image.load("player._yes.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (30, 30))
        self.hitbox =  pygame.Rect(x, y, 24, 24)
        self.speed = 4
        self.health = 100
        self.max_health = 100
    

# creats a player and sets starign postion
player = Player_model(80, 80)
class Weapon():
    def __init__(self, reach, cooldown, x, y, damage=10):
        self.ammo = 10
        self.max_ammo = 10
        self.reach = reach
        self.cooldown = cooldown
        self.damage = damage
        self.timer = 0 # 0 mean ready to attack
        self.hitbox = pygame.Rect(x, y, 20, 20) 
        # sets the radius from the player to 30
        self.radius = 30
        self.angle = 0
        # capital normaly mena class
        # the staring postion every time you open the game
        self.origonal = pygame.image.load("weapon.png").convert_alpha()
        self.origonal = pygame.transform.smoothscale(self.origonal, (20, 20))

        self.image = self.origonal
        
        
    def follow(self, player):
        
        mouse_x, mouse_y = pygame.mouse.get_pos()
        center_x, center_y = player.hitbox.center
                            # goes y and then x very specific
        angle = math.atan2(mouse_y - center_y, mouse_x - center_x)

        self.angle = angle
        # get the center of the players rect the take that 
        x = center_x + math.cos(angle) * self.radius
        y = center_y + math.sin(angle) * self.radius
                                                            # convers angle from radians to an angle
        self.image = pygame.transform.rotate(self.origonal, -math.degrees(angle) ) # negitive becasue pygame y is fliped
        # so that the player dosent orbit around its top left corner
        self.rect = self.image.get_rect(center= (x, y))
        self.hitbox = self.image.get_rect(center= (x, y))
        
     
    def update(self, dt):
        # cannot go bellow 0 its weird
        self.timer = max(0, self.timer - dt)
        

        

    def attack(self):
        if self.timer > 0: # if the timer is greater than 0 do nothing
            return
        
        self.timer = self.cooldown


class Bullet():
    def __init__(self, x, y,  angle, reach, owner, speed=10, damage=10) :
        self.owner = owner
        self.hitbox = pygame.Rect(0, 0, 20, 20)
        self.hitbox.center = (x, y)
        self.fx = float(x)
        self.fy = float(y)
        self.reach = reach
        self.distance = 0
        # thes lines take the angle tells us what way we are facing and speed tells us how far to move
        self.bx = math.cos(angle) * speed
        self.by = math.sin(angle) * speed
        self.damage = damage
        self.speed = speed
        self.origonal = bullet_image
        self.origonal = bullet_image
        self.image = self.origonal

    def update(self):
        
        self.fx += self.bx
        self.fy += self.by
        self.hitbox.center = (round(self.fx), round(self.fy))
        self.distance += self.speed



class EnemyWeapon():
    def __init__(self, x, y, cooldown, reach=300, speed=10, damage=10):
        self.radius = 30
        self.angle = 0
        self.timer = 0
        self.hitbox = pygame.Rect((0, 0, 20, 20))
        self.hitbox.center = (x, y)
        self.origonal = pygame.image.load("weapon.png").convert_alpha()
        self.origonal = pygame.transform.smoothscale(self.origonal, (20, 20))
        self.image = self.origonal
        self.cooldown = cooldown
        self.damage = damage
        self.speed = speed
        self.reach = reach
        self.distance_x = 0
        self.distance_y = 0
    def follow(self,player, entity):
        
        entity_x, entity_y = entity.hitbox.center
        center_x, center_y = player.hitbox.center
                            # goes y and then x very specific
        angle3 = math.atan2(entity_y - center_y, entity_x - center_x)

        self.angle = angle3

        # get the center of the players rect the take that 
        x = center_x + math.cos(angle3) * self.radius
        y = center_y + math.sin(angle3) * self.radius
                                                            # convers angle from radians to an angle
        self.image = pygame.transform.rotate(self.origonal, -math.degrees(angle3) ) # negitive becasue pygame y is fliped
        # so that the player dosent orbit around its top left corner
        self.rect = self.image.get_rect(center= (x, y))
        self.hitbox = self.image.get_rect(center= (x, y))
        
    def update(self, dt):
        self.timer = max(0, self.timer - dt)

    def attack(self):
        if self.timer > 0: # if the timer is greater than 0 do nothing
            return
        
        self.timer = self.cooldown

class Enemy():
    def __init__(self, x, y, image) :
        
        self.speed = 2
        self.health = 50
        self.max_health = 50
        self.angle = 0
        self.radius = 30
        self.hitbox = pygame.Rect(0, 0, 25, 25)
        self.hitbox.center = (x, y)
        self.weapon = EnemyWeapon(x + 40, y - 10, 0.75)  

        self.origonal = image
        # smoothscale blen pxiels together as they are trasnformed/ stretch shrucnk
        
        self.image = self.origonal
        self.rect = self.image.get_rect(center= (x, y))
    
    def follow(self, player):

        px, py = player.hitbox.center
        ex, ey = self.hitbox.center

        angle2 = math.atan2(py - ey, px - ex)

        self.angle = angle2

        self.image = pygame.transform.rotate(self.origonal, -math.degrees(angle2))

        self.rect = self.image.get_rect(center= self.hitbox.center)
        
enemys = []

enemy_files = {
    "summer": ("enemies/enemy_summer_1.png", "enemies/enemy_summer_2.png", "enemies/enemy_summer_3.png", "enemies/enemy_summer_4.png"),
    "winter": ("enemies/enemy_winter_1.png", "enemies/enemy_winter_2.png", "enemies/enemy_winter_3.png", "enemies/enemy_winter_4.png"),
    "fall": ("enemies/enemy_fall_1.png", "enemies/enemy_fall_2.png", "enemies/enemy_fall_3.png", "enemies/enemy_fall_4.png"),
    "spring": ("enemies/enemy_spring_1.png", "enemies/enemy_spring_2.png", "enemies/enemy_spring_3.png", "enemies/enemy_spring_4.png")
}

enemy_images = {}

for season, files in enemy_files.items():
    enemy_images[season] = [] # makes a empyty list for season
    for file in files:
        image = pygame.image.load(file)
        image = pygame.transform.scale(image, (25, 25))
        enemy_images[season].append(image) # adds the enmy to that list
    
    


def drawHealthBar(surface, x, y,width, hight , health, max_health):
    ratio = max(0, health)/max_health
    # background

   
    
    pygame.draw.rect(surface, (120, 0, 0), (x, y, width, hight)) # under thing
    pygame.draw.rect(surface, (0, 200, 0), (x, y, int(width * ratio), hight)) # jsut the green bar
    pygame.draw.rect(surface, (0, 0, 0), (x, y, width , hight), 2) # 2 is the width of the line
    
def enemyFire():
    pass

weapon1 = Weapon( 30, 0.5, (player.hitbox.x) + 40, (player.hitbox.y - 10))     
 

def move(entity, dx, dy, others=()):
  
    # walls pus the hitbox of all other enyitys
    blocked = walls +[o.hitbox for o in others if o is not entity]

    # gets player postion and then add the disance it has moved each time it moves 
    entity.hitbox.x += dx 
    for block in blocked:
        if entity.hitbox.colliderect(block):
            # this just cheks which wall you hit if its greater it was the right side of the player and the lef tside of the wall
            if dx > 0:
                # sets the players right edge to the walls left edge so you cant go through it
                entity.hitbox.right = block.left
            
            if dx < 0:
                entity.hitbox.left = block.right
    
    entity.hitbox.y += dy 
    for block in blocked:
        if entity.hitbox.colliderect(block):
            if dy > 0:
                entity.hitbox.bottom = block.top

            if dy < 0:
                entity.hitbox.top = block.bottom



class mapButton():
    next_y = 90

    def __init__(self, x, season, image, locked_image):
        self.image = image
        self.hitbox = pygame.Rect(0, 0, 360, 120)
        self.season = season
        self.hitbox = image.get_rect(topleft= (x, mapButton.next_y))
        self.locked_image = locked_image
        mapButton.next_y += 140
    def draw(self, surface):
        self.surface = surface
        if self.season in unlocked:
            surface.blit(self.image, self.hitbox)
        else:
            surface.blit(self.locked_image, self.hitbox)

upgrade_files = {
    "summer": ("upgrade_buttons/button_damage_summer.png", "upgrade_buttons/button_health_summer.png"),
    "winter": ("upgrade_buttons/button_damage_winter.png", "upgrade_buttons/button_health_winter.png"),
    "fall": ("upgrade_buttons/button_damage_fall.png", "upgrade_buttons/button_health_fall.png"),
    "spring": ("upgrade_buttons/button_damage_spring.png", "upgrade_buttons/button_health_spring.png")
}
damage_images = {}
health_images = {}

for season, (damage_file, health_file) in upgrade_files.items():
    damage_images[season] = pygame.image.load(damage_file)
    health_images[season] = pygame.image.load(health_file)

class upgradeButton():
    def __init__(self, x, y, images):
        self.images = images
        self.rect = images[season].get_rect(topleft = (x, y))
    def draw(self, surface, season):
        surface.blit(self.images[season], self.rect)
        
health_button = upgradeButton(900, 350, health_images)
damage_button = upgradeButton(900, 510, damage_images)

coins = 0     
def menuDraw():
    screen.blit(menu_background, (0, 0))
    pygame.font.init()
    font = pygame.font.SysFont("arial", 50)
    text = font.render(f"coins: {coins}", True,  (0, 0, 0))
    health_button.draw(screen, Current_level)
    damage_button.draw(screen, Current_level)
    screen.blit(text, (1000, 50))
    for button in buttons:
        button.draw(screen)
    
        
unlocked = {"summer"}       

buttons = [
    mapButton(20, "summer", button_summer, None),
    mapButton(20, "winter", button_winter, button_winter_locked),
    mapButton(20, "fall", button_fall, button_fall_locked),
    mapButton(20, "spring", button_spring, button_spring_locked)


]

clock = pygame.time.Clock()

clicked = False

running = True

state = "menu"

Current_level = "summer"

current_round = 0

damage_ug_cost = 20

health_ug_cost = 20

player_damage = 10

while running:
    dt = clock.tick(60) / 1000 # seconds secne last frame
    
    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            running = False
        
        if state == "menu":
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if health_button.rect.collidepoint(event.pos) and coins >= health_ug_cost:
                    coins -= health_ug_cost
                    player.max_health += 20
                    player.health = player.max_health
                    health_ug_cost += 20
                    print(player.max_health)
                if damage_button.rect.collidepoint(event.pos) and coins >= damage_ug_cost:
                    coins -= damage_ug_cost
                    player_damage += 5
                    damage_ug_cost += 20
                    print(player_damage)
            
            if event.type == pygame.MOUSEMOTION:
                for button in buttons:
                    if button.hitbox.collidepoint(event.pos):
                        Current_level = button.season
            
           

            if event.type == pygame.MOUSEBUTTONDOWN and event.button ==1:
                for button in buttons:
                    if button.hitbox.collidepoint(event.pos) and button.season in unlocked:
                        Current_level = button.season
                        loadLevel(Current_level)
                              
                        state = "play"

                

        if state == "play" and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            clicked = True
            if weapon1.timer == 0 and weapon1.ammo > 0:
                bullets.append(Bullet(weapon1.hitbox.centerx, weapon1.hitbox.centery, weapon1.angle, 300, owner=player, damage=player_damage))
                weapon1.attack()
                
        

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            clicked = False
        
    
    if state == "menu":
        menuDraw()
        
        
        pygame.display.flip()
    elif state == "play":
        
         
        # this is the player movent and 
        keys = pygame.key.get_pressed()
        # jsut tell me how much my player is moving
        distance_x = 0
        distance_y = 0
        if keys[pygame.K_a]:
            distance_x = -player.speed
        if keys[pygame.K_d]:
            distance_x = player.speed

        if keys[pygame.K_w]:
            distance_y = -player.speed

        if keys[pygame.K_s]:
            distance_y = player.speed

        move(player, distance_x, distance_y)

        for enemy in enemys:
            
            

            enemy.follow(player)
            enemy_dx = math.cos(enemy.angle) * enemy.speed
            enemy_dy = math.sin(enemy.angle) * enemy.speed
            move(enemy, enemy_dx, enemy_dy, enemys)
            enemy.rect.center = enemy.hitbox.center
            
            weapon = enemy.weapon
            weapon.follow(enemy, player)
            weapon.update(dt)

            

            if weapon.timer == 0:
                bullets.append(Bullet(weapon.hitbox.centerx, weapon.hitbox.centery, weapon.angle, reach=weapon.reach, owner=enemy, speed=weapon.speed, damage=weapon.damage))
                weapon.attack()

            
        # gets called every frame to check if youve moved and then update position
        
        weapon1.follow(player)
        weapon1.update(dt)
        screen.blit(backgrounds[Current_level], (0, 0))
        for wall in walls:
            screen.blit(wall_images[Current_level], wall)
        # uses pixels and cant be rotated without streatching
        for enemy in enemys:
            screen.blit(enemy.image, enemy.hitbox)
            screen.blit(enemy.weapon.image, enemy.weapon.hitbox)
            bar_width = int(enemy.max_health * 0.8)   # 50 health = 40 pixels
            bar_x = enemy.hitbox.centerx - bar_width // 2
            bar_y = enemy.hitbox.y - 15
            drawHealthBar(screen, bar_x , bar_y - 10, bar_width,  10, enemy.health, enemy.max_health)

        screen.blit(player.image, player.hitbox)
        screen.blit(weapon1.image, weapon1.hitbox)
        
      
        bar_width = int(player.max_health * 2)   # 100 health = 200 px, 120 = 240 px
        
        drawHealthBar(screen, 20, 10, bar_width, 20, player.health, player.max_health)
        # updates bullets postion and the if it hits a wall it gets removed from list
        for bullet in bullets:
            
            bullet.update()
            hit = False
            if bullet.distance >= bullet.reach:
                    bullets.remove(bullet)
                    continue
            if bullet.owner == player:
                for enemy in enemys:
                    if bullet.hitbox.colliderect(enemy.hitbox):
                        
                        enemy.health -= bullet.damage
                        if enemy.health <= 0:
                            enemys.remove(enemy)
                            coins += 20
                            
                        hit = True
                        break
                
            else:
                
                if bullet.hitbox.colliderect(player.hitbox):
                    print("round:", current_round, "damage:", bullet.damage)

                    player.health -= bullet.damage
                    if player.health <= 0:
                        player.hitbox.center = (80, 80)
                        player.health = player.max_health
                        state = "menu"
                        current_round = 0
                        
                    hit = True
                
            if hit:
                bullets.remove(bullet)
                continue
            screen.blit(bullet_images[Current_level], bullet.hitbox)
            for wall in walls:
                if bullet.hitbox.colliderect(wall):
                    bullets.remove(bullet)
                    break
                    
               
        
        pygame.display.flip()

        if not enemys:  
            player.hitbox.center = (80, 80)
            player.health = player.max_health  
            current_round += 1
            
          
                
            if current_round < 4:  
                loadLevel(Current_level)
            else:
                current_round = 0
                for  i, button in enumerate(buttons):
                    if button.season == Current_level and i + 1 < len(buttons):
                        unlocked.add(buttons[i + 1].season)
                state = "menu"

    

    





