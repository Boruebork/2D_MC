from world.Dimensions import Dimension
from world.Blocks import Block
from world.entity import Entity
class RegistryObject:
    name : str
    obj = None
    def __init__(self, name : str, obj):
        self.name = name
        self.obj = obj
    def get(self):
        return self.obj
class Registry:
    id : int
    dataType : type
    registryObjects = []
    def __init__(self, id : str, registryObject : type):
        self.id = id
        self.dataType = registryObject
    def get(self, i : int) -> RegistryObject:
        return self.registryObjects[i - 1]
    def register(self, name : str, registryObject):
        self.registryObjects.append(RegistryObject(name, registryObject))
DIMENSIONS = 1
BLOCKS = 2
ENTITIES = 3
class Registries:
    '''is a holder for all registries -> can be imported and will not lead to
    circular imports errors. You can use it's methods to create a new registry and use events to add new registry objects'''
    registries : list[Registry] = []
    def createRegistry(self,id : str, obj : type) -> None:
        self.registries.append(Registry(id, obj))
    def __init__(self):
        global registries
        registries = self
    def getRegistry(name : str) -> Registry:
        global registries
        return registries.registries[name]
    def initRegistries(self) -> None:
        '''used to create registries'''
        self.createRegistry("dimension", Dimension)
        self.createRegistry("block", Block)
        self.createRegistry("entities", Entity)
    def registerObject(self, registry : int, name : str, obj) -> None:
        self.registries[registry].register(name, obj)
    def registerEverything(self):
        self.registerObject(BLOCKS, "grass", Block(Block.Properties().setTextureByName("grass")))
registries : Registries
def getInstance() -> Registries:
    return registries
