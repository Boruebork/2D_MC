import event
from world.entity.Entity import Player
import GameEvents
import pygame
from world.Dimensions import Dimension
from world.Level import Level
from registry.CentralRegistry import *
OVERWORDLD : str = "overworld"
NETHER : str = "nether"
END : str = "end"
class Server:
    '''is a central class for handling logic, not really network based'''
    levels : dict[str, Level] = dict()
    player : Player
    def getLevel(self, key : str) -> Level:
        return self.levels.get(key)


    def __init__(self):
        self.player = Player()
        self.levels.update({OVERWORDLD: Level()})
        self.levels.update({NETHER: Level()})
        self.levels.update({END: Level()})
        
    def tick(self):
        '''is a central tick method for all the logic, ONLY called by main
        if you want to add some logic here use `GameEvents.ServerTickEvent.Pre()` and `GameEvents.ServerTickEvent.Post()` respectively'''
        event.getInstance().post(GameEvents.ServerTickEvent.Pre())
        for level in self.levels.values():
            level.tick()
            pygame.display.flip()
            level.renderTick(self.player)
        event.getInstance().post(GameEvents.ServerTickEvent.Post())