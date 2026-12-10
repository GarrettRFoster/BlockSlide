import pygame
import os

pygame.init()
boardWidth = 16
boardHeight = 12
blockSize = 50
screen = pygame.display.set_mode((blockSize*boardWidth,blockSize*boardHeight))
pygame.display.set_caption("Level Editor")
clock = pygame.time.Clock()
fps = 60
gameBoard = [[' ' for _ in range(boardHeight)] for _ in range(boardWidth)]

if os.path.isfile('Level1.txt'):
    with open('Level1.txt') as levelFile:
        lines = levelFile.read().splitlines()
        for j in range(len(lines)):
            for i in range(len(lines[j])):
                character = lines[j][i]
                gameBoard[i][j] = character

getColour = {' ':'purple','B':'brown','R':'blue','G':'green'}

mode = 'B'

def saveLevel():
    level = ''
    stringList = []
    for j in range(len(gameBoard[0])):
        for i in range(len(gameBoard)):
            stringList += [gameBoard[i][j]]
        stringList += ['\n']
    with open('Level1.txt', 'w') as levelFile:
        levelFile.write(level.join(stringList))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_b:
                mode = 'B'
            elif event.key == pygame.K_r:
                mode = 'R'
            elif event.key == pygame.K_p:
                mode = ' '
            elif event.key == pygame.K_s:
                saveLevel()
            elif event.key == pygame.K_g:
                mode = 'G'
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            i = event.pos[0] // 50
            j = event.pos[1] // 50
            gameBoard[i][j] = mode

    screen.fill('purple')
    borderSize = 1
    for i in range(len(gameBoard)):
        for j in range(len(gameBoard[i])):
            colour = getColour[gameBoard[i][j]]
            if gameBoard[i][j] != ' ':
                pygame.draw.rect(screen, colour, (i*blockSize+borderSize,
                    j*blockSize+borderSize,
                    blockSize-2*borderSize,
                    blockSize-2*borderSize))

    pygame.display.flip()
    clock.tick(fps)

pygame.quit()
