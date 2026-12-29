import sys
import pygame as p
from vecClass import *
from moonGolfPhysics import *
import random
running = True
generation = True
generationCounter = 0
lowRandom = -5

highRandom = 5
width, height = 800, 600
screen = p.display.set_mode((width, height))
black = (0, 0, 0)
projectiles = []
for i in range(100):
    projectiles.append(Ball((random.uniform(0.0,90.0)), 5, 5))
line_length = 1000
line_angle_degrees = 25
line_angle_radians = math.radians(line_angle_degrees)
line_endpoint_x = 100 + line_length * math.cos(line_angle_radians)
line_endpoint_y = height - line_length * math.sin(line_angle_radians)

# Draw the line


while running:
    while generation:
        for event in p.event.get():
            if event.type == p.QUIT:
                p.quit()
                sys.exit()

        screen.fill((0,255,0))

        for projectile in projectiles:
            projectile.update()
            p.draw.circle(screen, black, (((int(projectile.r.x))), height - ((int(projectile.r.y)))), 5)  # Draw the projectile as a circle
        p.draw.line(screen, black, (100, height), (line_endpoint_x, line_endpoint_y), 2)
        p.display.flip()
        p.time.Clock().tick(60)
        
        if all(ball.landed for ball in projectiles):
            generation = False
        

        
    projectiles = sorted(projectiles, key=lambda x: x.r.x, reverse=True)
     
    generationCounter += 1
    longestRangeProjectile = projectiles[0]
    bestAngle = longestRangeProjectile.launch_angle
    bestDistance = longestRangeProjectile.r.x
    projectiles.clear()
    projectiles.append(Ball((bestAngle), 5, 5))
    if highRandom > 0.5:
        lowRandom = -5/generationCounter
        highRandom = 5/generationCounter
    else:
        lowRandom = -0.5
        highRandom = 0.5

    print(bestAngle)
    print(bestDistance)
    
    for i in range(99):
        projectiles.append(Ball(((random.gauss(bestAngle, 5/generationCounter))), 5, 5) )

    generation = True
    