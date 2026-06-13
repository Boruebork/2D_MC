import pygame
import inputHandler
import event
import Config
import GameEvents
from registry.CentralRegistry import Registries
from world.Server import Server
event.init()
print("Staring process...")
event.getInstance().post(GameEvents.GameStartingEvent.ProcessLaunchedEvent())
print("Initing Pygame...")
pygame.init()
Config.SCREEN = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Minecraft")
print("Pygame Inited sucesfully!")
print("Initializing registries!")
registry = Registries()
registry.initRegistries()
print("Registering Everything!")
registry.registerEverything()
print("Registered Everythig sucesfully!")
print("Initializing server...")
server : Server = Server()
print("Server initialized sucessfully!!")
event.getInstance().post(GameEvents.GameStartingEvent.PygameInitializedEvent())
while True:
    server.tick()
    for event in pygame.event.get():
        inputHandler.handleInput(event, server.player)