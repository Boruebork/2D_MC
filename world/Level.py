import Config
import pygame
from registry import CentralRegistry
from registry.CentralRegistry import Registries, BLOCKS
from world.Blocks import Block
class Chunk:
    blocks : list[list[int]]
    id : int
    def __init__(self, id : int):
        self.id = id
        self.blocks = [[1 for j in range(Config.CHUNK_WIDTH)] for i in range(Config.CHUNK_HEIGHT)]
    
    def getChunkPos(self) -> int:
        return self.id*Config.CHUNK_WIDTH
    
    def tick(self):
        pass
    def renderTick(self, player):
        print("Render tick: `Chunk`")
        for i in range(len(self.blocks)):
            for j in range(len(self.blocks[i])):
                x : int = (self.getChunkPos() + j)*Config.BLOCK_SIZE - player.pos[0]*Config.BLOCK_SIZE
                y : int = Config.BLOCK_SIZE*i + player.pos[1]*Config.BLOCK_SIZE
                txt = CentralRegistry.Registries.getRegistry(BLOCKS).get(self.blocks[i][j]).get().properties.texture
                Config.SCREEN.blit(txt, (x,y))
class Level:
    activeChunks : list[Chunk] = []
    activeEntities = []
    def __init__(self):
        self.loadChunk(0)
        self.loadChunk(-1)

    def tick(self) -> None:
        for chk in self.activeChunks:
            chk.tick()
    def renderTick(self, player) -> None:
        print("Rnder tick! `Level`")
        for chk in self.activeChunks:
            chk.renderTick(player)
    def loadChunk(self, x : int) -> None:
        self.activeChunks.append(Chunk(x))
    
        