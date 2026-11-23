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

level = [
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



screen = pygame.display.set_mode((WIDTH, HIGHT))
pygame.display.set_caption("code app")

wall_image = pygame.image.load("wallSummer.png").convert()
wall_image = pygame.transform.scale(wall_image, (TILE, TILE))

beachBackground = pygame.image.load("beach_background.png").convert()


# this check the row in the level
for row_number, row in enumerate(level):
    # this checks if a character in that level is something
    for col_number, char in enumerate(row):
        if char == "#":
            wall = pygame.Rect(col_number * TILE, row_number * TILE, TILE, TILE) # takes cordinets and give them form
            walls.append(wall)


# makes a variable of the key you press kinda

class Player_model():
    def __init__(self, x, y):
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
        self.original = pygame.Surface((20, 20), pygame.SRCALPHA ) # adds a 4the valuse so that 0 = transparent
        # fills that specific space
        self.original.fill((0, 0, 0))

        self.image = self.original
        
        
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
        self.image = pygame.transform.rotate(self.original, -math.degrees(angle) ) # negitive becasue pygame y is fliped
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
    def __init__(self, x, y, angle, speed=10, damage=10) :
        
        self.hitbox = pygame.Rect(0, 0, 20, 20)
        self.hitbox.center = (x, y)
        # thes lines take the angle tells us what way we are facing and speed tells us how far to move
        self.bx = math.cos(angle) * speed
        self.by = math.sin(angle) * speed
        self.damage = damage
    
    def update(self):
    
        self.hitbox.x += self.bx
        self.hitbox.y += self.by
    

class Enemy():
    def __init__(self, x, y):
        self.speed = 2
        self.health = 100
        self.max_health = 100
        self.angle = 0
        self.radius = 30
        self.hitbox = pygame.Rect(0, 0, 25, 25)
        self.hitbox.center = (x, y)
        self.origonal = pygame.Surface((25, 25), pygame.SRCALPHA)
        
        self.origonal.fill((0, 0, 0))
        
        self.image = self.origonal
        self.rect = self.image.get_rect(center= (x, y))
    
    def follow(self, player):

        px, py = player.hitbox.center
        ex, ey = self.hitbox.center

        angle2 = math.atan2(py - ey, px - ex)

        self.angle = angle2

        self.image = pygame.transform.rotate(self.origonal, -math.degrees(angle2))

        self.rect = self.image.get_rect(center= self.hitbox.center)
    


enemy1 = Enemy(1000, 200)
enemy2 = Enemy(1000, 400)

class EnemyWeapon():
    def __init__(self, x, y, cooldown, damge=10, ):
        self.radius = 30
        self.angle = 0
        self.timer = 0
        self.hitbox = pygame.Rect((0, 0, 20, 20))
        self.hitbox.center = (x, y)
        self.origonal = pygame.Surface((20, 20), pygame.SRCALPHA)
        self.origonal.fill((0, 0, 0))
        self.image = self.origonal
        self.cooldown = cooldown
        self.damage = damge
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
        

numOfEnemys = 2

def drawHealthBar(surface, x, y,width, hight , health, max_health):
    ratio = max(0, health)/max_health
    # background
    
    pygame.draw.rect(surface, (120, 0, 0), (x, y, width, hight))
    pygame.draw.rect(surface, (0, 200, 0), (x, y, int(width * ratio), hight))
    pygame.draw.rect(surface, (0, 0, 0), (x, y, width, hight), 2) # 2 is the width of the line
    
def enemyFire():
    pass

weapon1 = Weapon( 30, 0.5, (player.hitbox.x) + 40, (player.hitbox.y - 10))     
weapon2 = EnemyWeapon(enemy1.hitbox.x + 40, enemy1.hitbox.y - 10, 0.5)  
weapon3 = EnemyWeapon(enemy2.hitbox.x + 40, enemy2.hitbox.y - 10, 0.5)   

def move(entity, dx, dy):
    """
    this is what makes collision
    first the hit box is set  plus equal to watever distane_x is 
    then it look though the walls list for the wlal cords
    then checks for collision between the palyer hit box and any wall in the list
    then it checks where you hit the wall
    then depending on where you hit the wall it sets your positon to that walls edge
    this is so you cannot pass right though the wall
    """
    # gets player postion and then add the disance it has moved each time it moves 
    entity.hitbox.x += dx 
    for wall in walls:
        if entity.hitbox.colliderect(wall):
            # this just cheks which wall you hit if its greater it was the right side of the player and the lef tside of the wall
            if dx > 0:
                # sets the players right edge to the walls left edge so you cant go through it
                entity.hitbox.right = wall.left
            
            if dx < 0:
                entity.hitbox.left = wall.right
    
    entity.hitbox.y += dy 
    for wall in walls:
        if entity.hitbox.colliderect(wall):
            if dy > 0:
                entity.hitbox.bottom = wall.top

            if dy < 0:
                entity.hitbox.top = wall.bottom

clock = pygame.time.Clock()

clicked = False

running = True

while running:
    dt = clock.tick(60) / 1000 # seconds secne last frame
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            clicked = True
            if weapon1.timer == 0 and weapon1.ammo > 0:
                bullets.append(Bullet(weapon1.hitbox.centerx, weapon1.hitbox.centery, weapon1.angle))
                weapon1.attack()
                
        

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            clicked = False

    if weapon2.timer == 0:
            bullets.append(Bullet(weapon2.hitbox.centerx, weapon2.hitbox.centery, weapon2.angle))
            weapon2.attack()
    if weapon3.timer == 0:
            bullets.append(Bullet(weapon3.hitbox.centerx, weapon3.hitbox.centery, weapon3.angle))
            weapon3.attack()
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

    enemy1.follow(player)
    enemy_dx = math.cos(enemy1.angle) * enemy1.speed
    enemy_dy = math.sin(enemy1.angle) * enemy1.speed
    move(enemy1, enemy_dx, enemy_dy)
    enemy1.rect.center = enemy1.hitbox.center
    
    enemy2.follow(player)
    enemy2_dx = math.cos(enemy2.angle) * enemy2.speed
    enemy2_dy = math.sin(enemy2.angle) * enemy2.speed
    move(enemy2, enemy2_dx, enemy2_dy)
    enemy2.rect.center = enemy2.hitbox.center

    # gets called every frame to check if youve moved and then update position
   
    
    
    weapon1.follow(player)
    weapon1.update(dt)
    weapon3.update(dt)
    weapon2.update(dt)
    weapon2.follow(enemy1, player)
    weapon3.follow(enemy2, player)
    screen.blit(beachBackground, (0, 0))
    for wall in walls:
        screen.blit(wall_image, wall)
    # uses pixels and cant be rotated without streatching
    pygame.draw.rect(screen, (240, 200, 60), player.hitbox)
    screen.blit(weapon1.image, weapon1.hitbox)
    screen.blit(weapon2.image, weapon2.hitbox)
    screen.blit(enemy1.image, enemy1.hitbox)
    screen.blit(enemy2.image, enemy2.hitbox)
    screen.blit(weapon3.image, weapon3.hitbox)
    
    drawHealthBar(screen, 20, 10, 200, 20, player.health, player.max_health)
    drawHealthBar(screen, 1000, 10, 200, 20, enemy1.health, enemy1.max_health)

    # updates bullets postion and the if it hits a wall it gets removed from list
    for bullet in bullets:
        bullet.update()
        for wall in walls:
            if bullet.hitbox.colliderect(wall):
                bullets.remove(bullet)
                break
            if bullet.hitbox.colliderect(player.hitbox):
                bullets.remove(bullet)
                player.health -= weapon2.damage
                if player.health <= 0:
                    player.hitbox.center = (80, 80)
                    player. health = 100
                print(player.health)
                break
            if bullet.hitbox.colliderect(enemy1.hitbox):
                bullets.remove(bullet)
                enemy1.health -= weapon1.damage
                if enemy1.health <= 0:
                    enemy1.hitbox.center = (1000, 200)
                    enemy1.health = 100
                print(enemy1.health)
                break
            if bullet.hitbox.colliderect(player.hitbox):
                bullets.remove(bullet)
                player.health -= weapon3.damage
                if player.health <= 0:
                    player.hitbox.center = (80, 80)
                    player. health = 100
                print(player.health)
                break
            if bullet.hitbox.colliderect(enemy2.hitbox):
                bullets.remove(bullet)
                enemy2.health -= weapon3.damage
                if enemy2.health <= 0:
                    enemy2.hitbox.center = (1000, 200)
                    enemy2.health = 100
                print(enemy2.health)
                break
            
        pygame.draw.rect(screen, (0, 0, 0), bullet.hitbox)
        
    pygame.display.flip()

print(enemy1.health)
    

    





