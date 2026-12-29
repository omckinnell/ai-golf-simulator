from vecClass import*
import pygame as p

dt = 0.01 #increment of time
g = Vec(0, -1.62, 0) #gravity
C = 0
pd = 0 #km/m^3
t = 0 #sec
step = 10
launch_speed = 20 #m/s
mass = 0.045 #kg
radius = 0.021335 #m
landed = False
wind = Vec(0,0,0)
height = 600
line_length = 1000
line_angle_degrees = 25
line_angle_radians = math.radians(line_angle_degrees)
line_endpoint_x = 100 + line_length * math.cos(line_angle_radians)
line_endpoint_y = height - line_length * math.sin(line_angle_radians)
line_start = Vec(100, height, 0) 
line_end = Vec(line_endpoint_x, line_endpoint_y, 0)  

class Ball:

    def __init__(self, launch_angle, radius, mass):
        
        self.launch_angle = launch_angle

        velx = launch_speed * math.cos(math.radians(self.launch_angle)) #changes launch speed into X velocity
        vely = launch_speed * math.sin(math.radians(self.launch_angle)) #changes launch speed into Y velocity

        
        self.v = Vec(velx, vely, 0) #set velocity
        self.r = Vec(0, 0, 0) #set position

        self.mass = mass #set mass
        self.radius = radius #set radius
        self.area = math.pi * self.radius**2

        self.t = t #set time
        self.landed = landed #set landed state

        self.wind = wind #set wind

        self.max_height = 0 #set variable for max height
        self.hit_max_height = False #set state of hitting max height
        
    def dragforce(self, velocity, area):

        velair = velocity - self.wind
        return ((-0.5 * C * (area) * pd * mag(velair)**2) * norm(velair))
    
    def line_collision(self):
        # Create rects for the line and the ball
        m = (line_end.y - line_start.y) / (line_end.x - line_start.x)
        b = line_start.y - m * line_start.x

    # line y at balls x
        line_y = m * self.r.x + b

        
        return line_y - self.radius <= height - self.r.y <= line_y + self.radius

    def land(self):
        
        if self.line_collision():
            self.landed = True
    def update(self):

        def move(self):

            for i in range(int(step)):
                
                d_accel = self.dragforce(self.v, self.area) / self.mass #calculate acceleration due to drag
                self.a = d_accel + g #add to gravity and set net acceleration
                
                self.a += wind
                if self.landed == False:
                    
                    self.v += self.a * dt #update vel based on accel
                    self.r += self.v * dt #update position based on vel
                    self.t += dt #update time
        
                self.land() #check if ball has landed

                if self.landed == True: #if it has landed
                    
                    #prints information
                    return
           
        move(self)