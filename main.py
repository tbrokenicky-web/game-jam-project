import pygame 
import time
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
    "#................##............#",
    "#..............................#",
    "#..............................#",
    "#..............................#",
    "#..............................#",
    "#.######.......................#",
    "#......#.......................#",
    "#......#.......................#",
    "#......#.......................#",
    "#......#####...................#",
    "#..........#...................#",
    "#..............................#",
    "#..............................#",
    "#..............................#",
    "################################",
]



screen = pygame.display.set_mode((WIDTH, HIGHT))
pygame.display.set_caption("code app")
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
    

# creats a player and sets starign postion
player = Player_model(80, 80)
class Weapon():
    def __init__(self, reach, cooldown, x, y):
        self.ammo = 10
        self.max_ammo = 10
        self.reach = reach
        self.cooldown = cooldown
        self.timer = 0 # 0 mean ready to attack
        self.weapon_body = pygame.Rect(x, y, 20, 20)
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
        # get the center of the players hitbox the take that 
        x = center_x + math.cos(angle) * self.radius
        y = center_y + math.sin(angle) * self.radius
                                                            # convers angle from radians to an angle
        self.image = pygame.transform.rotate(self.original, -math.degrees(angle) ) # negitive becasue pygame y is fliped
        # so that the player dosent orbit around its top left corner
        self.rect = self.image.get_rect(center= (x, y))
     
    def update(self, dt):
        # cannot go bellow 0 its weird
        self.timer = max(0, self.timer - dt)
        

        

    def attack(self):
        if self.timer > 0: # if the timer is greater than 0 do nothing
            return
        
        self.timer = self.cooldown


class Bullet():
    def __init__(self, x, y, angle, speed=10, damage=10) :
        
        self.rect = pygame.Rect(0, 0, 20, 20)
        self.rect.center = (x, y)
        # thes lines take the angle tells us what way we are facing and speed tells us how far to move
        self.bx = math.cos(angle) * speed
        self.by = math.sin(angle) * speed
        self.damage = damage
    
    def update(self):
    
        self.rect.x += self.bx
        self.rect.y += self.by
    

class Enemy():
    def __init__(self, x, y):
        self.image = pygame.Surface((25, 25))
        self.image.fill((255, 0, 0))
        self.rect = self.image.get_rect(center= (x, y))
        self.speed = 2
        self.health = 100
        self.angle = 0
    
    def follow(self, player):

        player_x, player_y = player.hitbox.center
        enemy1_x, enemy1_y = enemy1.rect.center

        angle2 = math.atan2(enemy1_y - player_y, enemy1_x - player_x)

        self.angle = angle2

        self.image = pygame.transform.rotate(self.image, -math.degrees(angle2))

        self.ex = math.cos(angle2) * self.speed
        self.ey = math.sin(angle2) * self.speed

        ex = self.ex
        ey = self.ey

        self.rect = self.image.get_rect(center= (ex, ey))

        





        

enemy1 = Enemy(1000, 200)

class EnemyWeapon():
    def __init__(self, x, y, cooldown):
        self.body = pygame.Rect(x, y, 20, 20)

weapon1 = Weapon( 30, 0.5, (player.hitbox.x) + 40, (player.hitbox.y - 10))     
       
def move(player, distance_x, distance_y):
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
    player.hitbox.x += distance_x
    for wall in walls:
        if player.hitbox.colliderect(wall):
            # this just cheks which wall you hit if its greater it was the right side of the player and the lef tside of the wall
            if distance_x > 0:
                # sets the players right edge to the walls left edge so you cant go through it
                player.hitbox.right = wall.left
            
            if distance_x < 0:
                player.hitbox.left = wall.right
    
    player.hitbox.y += distance_y
    for wall in walls:
        if player.hitbox.colliderect(wall):
            if distance_y > 0:
                player.hitbox.bottom = wall.top

            if distance_y < 0:
                player.hitbox.top = wall.bottom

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
                bullets.append(Bullet(weapon1.rect.centerx, weapon1.rect.centery, weapon1.angle))
                weapon1.attack()
                


        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            clicked = False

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

    # gets called every frame to check if youve moved and then update position
    move(player, distance_x, distance_y)
    weapon1.follow(player)
    weapon1.update(dt)
    enemy1.follow(player)
    screen.fill((211, 211, 211))
    for wall in walls:
         # where to dispaly, what color, where and how big
        # rect means draw a retangle
        pygame.draw.rect(screen, (255, 255, 255), wall) 
    # uses pixels and cant be rotated
    pygame.draw.rect(screen, (240, 200, 60), player.hitbox)
    screen.blit(weapon1.image, weapon1.rect)
    screen.blit(enemy1.image, enemy1.rect)
    # updates bullets postion and the if it hits a wall it gets removed from list
    for bullet in bullets:
        bullet.update()
        for wall in walls:
            if bullet.rect.colliderect(wall):
                bullets.remove(bullet)
                break

        pygame.draw.rect(screen, (0, 0, 0), bullet.rect)
    
    pygame.display.flip()
    

    





