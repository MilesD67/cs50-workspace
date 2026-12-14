import pgzrun

WIDTH = 800
HEIGHT = 600

alien = Actor('alien')
ball = Actor('ball')
alien.pos = 400, 300
speed = 10
ball.speed = 40


def draw():
    screen.fill("white")
    alien.draw()
    ball.draw()
    screen.draw.text(str(alien.x), (10, 10), color="black")

def update():
    move_alien()
    move_ball()

def move_ball():
    ball.x += 3
    ball.y += 3
if ball.x > WIDTH:
    ball.x = 100
if ball.x < 0:
    ball.x = 0

if ball.y > HEIGHT:
    ball.y = 100
if ball.y < 0:
    ball.y = 0


def move_alien():
    if keyboard.right:
        alien.x += speed
    # Get started:
    # Add controls so the alien can move in all 4 directions

    if keyboard.left:
    # then...
        alien.x += -speed
    if keyboard.up:
        alien.y += -speed
    if keyboard.down:
        alien.y += speed

    if alien.x > WIDTH:
        alien.x = 400
    if alien.x < 0:
        alien.x = 400

    if alien.y > HEIGHT:
        alien.y = 300
    if alien.y < 0:
        alien.y = 300





pgzrun.go()
