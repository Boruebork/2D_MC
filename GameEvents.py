from event import Event


class GameStartingEvent:
    class ProcessLaunchedEvent(Event):
        pass
    class PygameInitializedEvent(Event):
        pass
class ServerTickEvent:
    class Pre(Event):
        pass
    class Post(Event):
        pass
class RegistryEvent:
    class NewRegistryEvent(Event):
        pass