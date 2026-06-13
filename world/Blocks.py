from __future__ import annotations
import pygame
import Config

class Block:
    class Properties:
        texture = None
        name = None
        breakSpeed = None
        def __init__(self):
            pass
        @classmethod
        def of():
            return Block.Properties()
        def setBreakSpeed(self, speed : int):
            self.breakSpeed = speed
            return self; 
        def setTextureByName(self,id : str) -> Properties: #ignore: type
            txt = pygame.image.load(f'resources/textures/block/{id}.png')
            pygame.transform.scale(txt, (Config.BLOCK_SIZE, Config.BLOCK_SIZE))
            self.texture = txt
            return self
    properties : Properties
    '''is a data holder containing data for the respective integer in the `Chunk.blocks`'''
    def __init__(self, prop : Properties):
        self.properties = prop