import pygame
import sys
import Config
def handleExitInput(event) -> None:
    if event.type == pygame.QUIT:
        sys.exit()
<<<<<<< HEAD
def  handleMovementInput(event, player) -> None:
    if event.type == pygame.K_w:
        player.pos[1] += Config.SPEED
    if event.type == pygame.K_s:
        player.pos[1] -= Config.SPEED
    if event.type == pygame.K_a:
        player.pos[0] -= Config.SPEED
    if event.type == pygame.K_d:
        player.pos[0] += Config.SPEED
def handleInput(event, player) -> None:
    handleExitInput(event)   
    handleMovementInput(event, player)
=======
def handleContinuousMovement(player) -> None:
    # Получаем состояние всех клавиш (True, если зажата)
    keys = pygame.key.get_pressed()
    
    if keys[pygame.K_w]:
        player.pos[1] -= Config.SPEED  # Вверх
    if keys[pygame.K_s]:
        player.pos[1] += Config.SPEED  # Вниз
    if keys[pygame.K_a]:
        player.pos[0] -= Config.SPEED  # Влево
    if keys[pygame.K_d]:
        player.pos[0] += Config.SPEED  # Вправо

def handleInput(event, player) -> None:
    handleExitInput(event)   
>>>>>>> 96af682 (last upate before the storm)
