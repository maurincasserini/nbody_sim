from matplotlib import pyplot as plt
import numpy as np
import math
time = 0.2 # size of timesteps
G = 10 # gravitational constant

class Planet:
    def __init__(self, mass, x, y, z, velocity_x, velocity_y, velocity_z):
        self.mass = mass
        self.velocity_x = velocity_x
        self.velocity_y = velocity_y
        self.velocity_z = velocity_z
        self.acceleration_x = 0
        self.acceleration_y = 0
        self.acceleration_z = 0
        self.x = x
        self.y = y
        self. z = z

    def calculate_acceleration(self, planet_2): # calculate acceleration
        distance_x = planet_2.x - self.x
        distance_y = planet_2.y - self.y
        distance_z = planet_2.z - self.z

        # we are using a common simple softening technique which doesn't change our simulation much except when the distance of two planets gets very small

        distance_squared = distance_x ** 2 + distance_y ** 2 + distance_z ** 2
        denominator = (distance_squared + 1)**1.5

        self.acceleration_x += G * planet_2.mass * distance_x / denominator
        self.acceleration_y += G * planet_2.mass * distance_y / denominator
        self.acceleration_z += G * planet_2.mass * distance_z / denominator

    def calculate_velocities(self, time): #calculate velocity
        self.velocity_x += self.acceleration_x * time
        self.velocity_y += self.acceleration_y * time
        self.velocity_z += self.acceleration_z * time

    def move(self, time, camera_distance): # move objects
        self.x += self.velocity_x * time
        self.y += self.velocity_y * time
        self.z += self.velocity_z * time

        # make a virtual box of the size of our view with a z limited to ten (how far objects can get away from us) and make them bounce of the walls of the virtual box

        if self.x > 50*(self.z + camera_distance) or self.x < -50*(self.z + camera_distance):
            self.x = max(-50*(self.z + camera_distance), min(50*(self.z + camera_distance), self.x))
            self.velocity_x *= -0.8
        if self.y > 50*(self.z + camera_distance) or self.y < -50*(self.z + camera_distance):
            self.y = max(-50*(self.z + camera_distance), min(50*(self.z + camera_distance), self.y))
            self.velocity_y *= -0.8
        if self.z > 10 or self.z < 0:
            self.z = max(0, min(10, self.z))
            self.velocity_z *= -0.8

        self.acceleration_x = 0
        self.acceleration_y = 0
        self.acceleration_z = 0

def plot(planeten):

    x_list = [planet.x for planet in planeten]
    y_list = [planet.y for planet in planeten]
    z_list = [planet.z for planet in planeten]

    plt.clf()
    planet_sizes = [math.cbrt((3 * planet.mass) / (4 * math.pi)) for planet in planeten]
    plt.scatter(np.array(x_list) / (np.array(z_list) + camera_distance),
                np.array(y_list) / (np.array(z_list) + camera_distance),
                s=np.array(1 + (10 * np.array(planet_sizes)) / (np.array(z_list) + camera_distance)) ** 2, # sizes the object correctly dependent on its volume
                vmin=0.1,
                vmax=0.9,
                cmap="gray",
                c=[1 - (planet.z * 0.1) for planet in planeten] # closer planets appear brighter than ones further away
                )
    plt.xlim(-51, 51)
    plt.ylim(-51, 51)
    plt.pause(0.001)

sun = Planet(1000, 0, 0, 5, 0, 0, 0)
mercury = Planet(0.05, 10, 0, 5, 0, 31.1, 0)
venus = Planet(0.8, 18, 0, 8, -4.8, 20.8, 0)
earth = Planet(1, 28, 0, 5, 0, 18.7, 0)
mars = Planet(0.3, 40, 0, 2, 2.2, 15.5, 0)
jupiter = Planet(20, 65, 0, 8, -1.5, 11.9, 0)
saturn = Planet(12, 90, 0, 2, 1.5, 10.2, 0)
planeten = [sun, mercury, venus, earth, mars, jupiter, saturn]

camera_distance = 0.5
plt.ion()
plt.style.use('dark_background')
while True:     # calculate everything in order first and then plot it
    for planet_1 in planeten:
        for planet_2 in planeten:
            if planet_1 == planet_2:
                continue
            planet_1.calculate_acceleration(planet_2)
    for planet in planeten:
        planet.calculate_velocities(time)
    for planet in planeten:
        planet.move(time, camera_distance)

    plot(planeten)