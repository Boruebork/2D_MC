<<<<<<< HEAD
class Entity:
    pos : list[int] = [0, 0]
=======
import pygame
import Config
class Entity:
    pos : list[float] = [0, 0]
>>>>>>> 96af682 (last upate before the storm)
    hitbox_size : list[int] = [1, 2]
    def move(self, x : int, y :int):
        self.pos[0] += x
        self.pos[1] += y
    def tick(self) -> None:
        pass
<<<<<<< HEAD
=======
    def renderTick(self, player) -> None:
        self.renderHitbox(player)
    def renderHitbox(self, player) -> None: #ignore: type
        half_screen_w = Config.SCREEN.get_width() // 2
        half_screen_h = Config.SCREEN.get_height() // 2
        x : float = self.pos[0] - player.pos[0] + half_screen_w - self.hitbox_size[0]/2*Config.BLOCK_SIZE
        y : float = self.pos[1] - player.pos[1] + half_screen_h - self.hitbox_size[1]/2*Config.BLOCK_SIZE
        pygame.draw.rect(Config.SCREEN, (0, 0, 0), (x, y,self.hitbox_size[0]*Config.BLOCK_SIZE , self.hitbox_size[1]*Config.BLOCK_SIZE), width=2)
        print(f'Rendering hitbox for entity: {self}')
>>>>>>> 96af682 (last upate before the storm)
class Player(Entity):
    def __init__(self):
        super().__init__()
        self.hitbox_size = [1, 2]