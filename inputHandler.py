import pygame
import sys
import Config
def handleExitInput(event) -> None:
    if event.type == pygame.QUIT:
        sys.exit()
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