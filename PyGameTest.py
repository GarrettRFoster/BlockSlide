import pygame
from functools import cmp_to_key

pygame.init()

boardWidth = 16
boardHeight = 12
blockSize = 50
screen = pygame.display.set_mode((blockSize*boardWidth,blockSize*boardHeight))
pygame.display.set_caption("Hello Pygame")
clock = pygame.time.Clock()
fps = 60
gameBoard = [['' for _ in range(boardHeight)] for _ in range(boardWidth)]
for i in range(len(gameBoard)):
    gameBoard[i][0] = 'B'
    gameBoard[i][len(gameBoard[i])-1] = 'B'
for j in range(len(gameBoard[0])):
    gameBoard[0][j] = 'B'
    gameBoard[len(gameBoard)-1][j] = 'B'
gameBoard[10][7] = 'B'
gameBoard[5][8] = 'B'

rocks = [(5,6),(6,4)]
rockCurrentPos = {}
rockFinalPos = {}
for r in rocks:
    rockCurrentPos[r] = pygame.math.Vector2(r[0]*blockSize,r[1]*blockSize)
    rockFinalPos[r] = rockCurrentPos[r]
    gameBoard[r[0]][r[1]] = 'R'
sliding = False

getDirection = {'up':(0,-1),'down':(0,1),'right':(1,0),'left':(-1,0)}
getSortFunction = {
    'up': lambda x,y: x[1]-y[1],
    'down': lambda x,y: y[1]-x[1],
    'right': lambda x,y: y[0]-x[0],
    'left': lambda x,y: x[0]-y[0]}

def onBoard(point):
    i = point[0]
    j = point[1]
    if i > 0 and i < len(gameBoard):
        if j > 0 and j < len(gameBoard[i]):
            return True
    return False

def slideRocks(direction):
    global rocks
    global rockCurrentPos
    global rockFinalPos
    global sliding
    rocks.sort(key=cmp_to_key(getSortFunction[direction]))
    sliding = True
    newRockCurrentPos = {}
    newRockFinalPos = {}
    newRocks = []
    for r in rocks:
        dirCoords = getDirection[direction]
        iDir = dirCoords[0]
        jDir = dirCoords[1]
        i = r[0]
        j = r[1]
        nextCoords = (i+iDir,j+jDir)
        while onBoard(nextCoords) and gameBoard[nextCoords[0]][nextCoords[1]] == '':
            i = nextCoords[0]
            j = nextCoords[1]
            nextCoords = (i+iDir,j+jDir)
        newRocks += [(i,j)]
        newRockFinalPos[(i,j)] = pygame.math.Vector2(i*blockSize,j*blockSize)
        newRockCurrentPos[(i,j)] = rockFinalPos[r]
        gameBoard[r[0]][r[1]] = ''
        gameBoard[i][j] = 'R'
    rocks = newRocks
    rockCurrentPos = newRockCurrentPos
    rockFinalPos = newRockFinalPos

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if not sliding:
                if event.key == pygame.K_DOWN:
                    slideRocks('down')
                elif event.key == pygame.K_RIGHT:
                    slideRocks('right')
                elif event.key == pygame.K_LEFT:
                    slideRocks('left')
                elif event.key == pygame.K_UP:
                    slideRocks('up')

    if sliding:
        anySliding = False
        for r in rocks:
            rockCurrentPos[r] = rockCurrentPos[r].move_towards(rockFinalPos[r], 5)
            if rockCurrentPos[r] != rockFinalPos[r]:
                anySliding = True
        sliding = anySliding

    screen.fill('purple')
    borderSize = 1
    for i in range(len(gameBoard)):
        for j in range(len(gameBoard[j])):
            if gameBoard[i][j] == 'B':
                pygame.draw.rect(screen, 'brown', (i*blockSize+borderSize,
                    j*blockSize+borderSize,
                    blockSize-2*borderSize,
                    blockSize-2*borderSize))
    for r in rocks:
        pygame.draw.rect(screen, 'blue', (rockCurrentPos[r][0]+1,
            rockCurrentPos[r][1]+1,
            blockSize - 2*borderSize,
            blockSize - 2*borderSize))

    pygame.display.flip()
    
    clock.tick(fps)

pygame.quit()
