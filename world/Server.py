import event
from world.entity.Entity import Player
import GameEvents
import pygame
<<<<<<< HEAD
from world.Dimensions import Dimension
from world.Level import Level
from registry.CentralRegistry import *
OVERWORDLD : str = "overworld"
NETHER : str = "nether"
END : str = "end"
=======
import Config
from world.Dimensions import Dimension
from world.Level import Level
from registry.CentralRegistry import *

OVERWORDLD : str = "overworld"
NETHER : str = "nether"
END : str = "end"

>>>>>>> 96af682 (last upate before the storm)
class Server:
    '''is a central class for handling logic, not really network based'''
    levels : dict[str, Level] = dict()
    player : Player
<<<<<<< HEAD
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
=======
    
    def getLevel(self, key : str) -> Level:
        return self.levels.get(key)

    def __init__(self):
        self.player = Player()
        self.levels.update({OVERWORDLD: Level(self.player)})
        """self.levels.update({NETHER: Level()})
        self.levels.update({END: Level()})"""
        
    def tick(self):
        '''is a central tick method for all the logic, ONLY called by main'''
        event.getInstance().post(GameEvents.ServerTickEvent.Pre())
        
        # 1. Сначала просто обновляем логику (tick) всех миров, БЕЗ отрисовки
        for level in self.levels.values():
            level.tick()
            
        # 2. Очищаем экран перед каждым новым кадром (например, синим цветом неба)
        Config.SCREEN.fill((135, 206, 235)) 
        
        # 3. Рисуем ТОЛЬКО ОДИН текущий мир, в котором находится игрок (сейчас это Overworld)
        current_level = self.getLevel(OVERWORDLD)
        current_level.renderTick(self.player)
        
        # 4. И только ТЕПЕРЬ, когда всё нарисовано, обновляем экран!
        pygame.display.flip()
        
        event.getInstance().post(GameEvents.ServerTickEvent.Post())
>>>>>>> 96af682 (last upate before the storm)
