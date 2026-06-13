class Dimension:
    id : int
    def __init__(self, id : str):
        self.id = id
    
    def getId(self) -> str:
        return self.id
dimensions : list[Dimension]