import Config
import pygame
from registry import CentralRegistry
<<<<<<< HEAD
=======
from world.entity.Entity import Entity
>>>>>>> 96af682 (last upate before the storm)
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
<<<<<<< HEAD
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

=======
        chunk_start_x = self.getChunkPos() * Config.BLOCK_SIZE
        
        # Получаем динамический центр экрана
        half_screen_w = Config.SCREEN.get_width() // 2
        half_screen_h = Config.SCREEN.get_height() // 2

        for i in range(len(self.blocks)):
            for j in range(len(self.blocks[i])):
                
                # Формула с учетом центра экрана:
                # [Старт чанка + Смещение блока] - [Позиция игрока] + [Центр экрана]
                x : float = (chunk_start_x + (j * Config.BLOCK_SIZE)) - player.pos[0]*Config.BLOCK_SIZE + half_screen_w
                y : float = (i * Config.BLOCK_SIZE) - player.pos[1]*Config.BLOCK_SIZE + half_screen_h
                
                txt = CentralRegistry.Registries.getRegistry(BLOCKS).get(self.blocks[i][j]).get().properties.texture
                Config.SCREEN.blit(txt, (x, y))

class Level:
    activeChunks : list[Chunk] = []
    activeEntities : list[Entity] = []
    def __init__(self, player):
        self.loadChunk(0)
        self.loadChunk(-1)
        self.spawnEntity(player)
    def spawnEntity(self, entity):
        self.activeEntities.append(entity)
>>>>>>> 96af682 (last upate before the storm)
    def tick(self) -> None:
        for chk in self.activeChunks:
            chk.tick()
    def renderTick(self, player) -> None:
<<<<<<< HEAD
        print("Rnder tick! `Level`")
        for chk in self.activeChunks:
            chk.renderTick(player)
=======
        for chk in self.activeChunks:
            chk.renderTick(player)
        for ent in self.activeEntities:
            ent.renderTick(player)
>>>>>>> 96af682 (last upate before the storm)
    def loadChunk(self, x : int) -> None:
        self.activeChunks.append(Chunk(x))
    
        