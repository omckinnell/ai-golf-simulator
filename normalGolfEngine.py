from vecClass import*


dt = 0.01 #increment of time
g = Vec(0, -9.8, 0) #gravity
C = 0.2
pd = 1.2 #km/m^3
t = 0 #sec
step = 10
launch_speed = 45 #m/s

spin_Attrition = 60
mass = 0.045 #kg
radius = 0.021335 #m
landed = False
wind = Vec(0,0,0)
magnusC = 3e-5

class Ball:

    def __init__(self, launch_angle):
        
        self.launch_angle = launch_angle
        self.spin_rate = Vec(0,0,500)

        velx = launch_speed * math.cos(math.radians(self.launch_angle)) #changes launch speed into X velocity
        vely = launch_speed * math.sin(math.radians(self.launch_angle)) #changes launch speed into Y velocity

        self.launch_height = 8
        
        self.v = Vec(velx, vely, 0) #set velocity
        self.r = Vec(0, self.launch_height, 0) #set position

        self.mass = mass #set mass
        self.radius = radius #set radius
        self.area = math.pi * self.radius**2

        self.t = t #set time
        self.landed = landed #set landed state

        self.wind = wind #set wind

        # self.max_height = 0 #set variable for max height
        # self.hit_max_height = False #set state of hitting max height
        
    def dragforce(self, velocity, area):

        velair = velocity - self.wind
        return ((-0.5 * C * (area) * pd * mag(velair)**2) * norm(velair))
    
    def land(self):


        if self.r.y <= 0: #if ball hits ground

            self.landed = True #set landed to true
    def magnusforce(self, velocity, spin):
        velair = velocity - self.wind
        magnusF = (magnusC * (cross(spin, velair)))
        if self.spin_rate.z > 0:
                    
            self.spin_rate.z += -(spin_Attrition * dt)
        return magnusF

    
    def update(self):

        def move(self):
            global dt
            
            for i in range(int(step)):
                
                magnusF = self.magnusforce(self.v, self.spin_rate) / self.mass
                
                d_accel = self.dragforce(self.v, self.area) / self.mass #calculate acceleration due to drag
                
                
                self.a = d_accel + g + magnusF#add to gravity and set net acceleration
                
                
                if self.landed == False:
                    
                    self.v += self.a * dt #update vel based on accel
                    self.r += self.v * dt #update position based on vel
                    self.t += dt #update time
        
                self.land() #check if ball has landed

                if self.landed == True: #if it has landed
                    
                    #prints information
                    return
            
        move(self)