class Entity:
    pos : list[int] = [0, 0]
    hitbox_size : list[int] = [1, 2]
    def move(self, x : int, y :int):
        self.pos[0] += x
        self.pos[1] += y
    def tick(self) -> None:
        pass
class Player(Entity):
    def __init__(self):
        super().__init__()
        self.hitbox_size = [1, 2]