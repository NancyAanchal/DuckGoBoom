from cmu_graphics import *
import math

def onAppStart(app):
    # Water background
    app.waves = []
    # Create multiple wave layers for depth
    for i in range(5):
        app.waves.append({
            'y': 100 + i * 80,
            'speed': 2 + i * 0.5,
            'amplitude': 15 + i * 3,
            'offset': i * 50
        })
    app.counter = 0

    # Maze walls
    borderThickness = 0.03
    wallThickness = 0.03
    
    app.wallProportions = [
        # Outer border
        (0, 0, 1, borderThickness),  
        (0, 1 - borderThickness, 1, borderThickness),  
        (0, 0, borderThickness, 1),  
        (1 - borderThickness, 0, borderThickness, 1),  
        
        # Interior walls
        (0.25, 0.125, wallThickness, 0.3),
        (0.55, 0.2, wallThickness, 0.25),
        (0.15, 0.5, 0.35, wallThickness),
        (0.625, 0.375, 0.3, wallThickness),
        (0.375, 0.625, wallThickness, 0.25),
        (0.7, 0.575, wallThickness, 0.3),
        (0.125, 0.8, 0.25, wallThickness),
        (0.5, 0.75, 0.375, wallThickness),
    ]

    # Ducky setup
    app.charX = 0.9
    app.charY = 0.9  
    app.charSize = 30  
    app.charSpeed = 0.01  
    app.charImage = 'images/SmartDucky.png' 

    
def redrawAll(app):
    # Draw gradient background
    for i in range(app.height):
        blue = 100 + i * (155 / app.height)
        fill = rgb(0, 100 + i * (0.15 * 400 / app.height), blue)
        drawRect(0, i, app.width, 1, fill=fill)
    
    # Draw animated waves
    for wave in app.waves:
        drawWave(app, wave)

    drawMaze(app)

    # Draw character
    charX = app.charX * app.width
    charY = app.charY * app.height
    drawImage(app.charImage, charX, charY, width=app.charSize*2, height=app.charSize*2, align='center')


def drawWave(app, wave):
    points = []
    
    # Top wavy line
    for x in range(0, app.width + 1, 10):
        y = wave['y'] + wave['amplitude'] * math.sin((x + app.counter * wave['speed'] + wave['offset']) * 0.02)
        points.extend([x, y])
    
    # Bottom of screen
    points.extend([app.width, app.height, 0, app.height])
    
    # Semi-transparent wave
    opacity = 30 - len(app.waves) * 3
    drawPolygon(*points, fill=rgb(150, 200, 255), opacity=opacity)


def drawMaze(app):
    # Draw all walls as black rectangles, scaled to screen size
    for wallProp in app.wallProportions:
        xProp, yProp, widthProp, heightProp = wallProp
        x = xProp * app.width
        y = yProp * app.height
        width = widthProp * app.width
        height = heightProp * app.height
        drawRect(x, y, width, height, fill='black')


def onStep(app):
    app.counter += 1

def onKeyHold(app, keys):
    # Store old position
    oldX = app.charX
    oldY = app.charY
    
    # Move character based on arrow keys
    if 'left' in keys:
        app.charX -= app.charSpeed
    if 'right' in keys:
        app.charX += app.charSpeed
    if 'up' in keys:
        app.charY -= app.charSpeed
    if 'down' in keys:
        app.charY += app.charSpeed
    
    if checkCollision(app):
        # Undo movement if collision detected
        app.charX = oldX
        app.charY = oldY


def checkCollision(app):
    return False

runApp(width=400, height=400)