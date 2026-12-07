import pgzrun

WIDTH = 800
HEIGHT = 600

alien = Actor('alien')
alien.pos = 400, 300


def draw():
    screen.fill("white")
    alien.draw()
    screen.draw.text(str(alien.x), (10, 10), color="black")

def update():
    if keyboard.right:
        alien.x += 2
    # Get started:
    # Add controls so the alien can move in all 4 directions
if ____:
    # then...
    ____



pgzrun.go()
