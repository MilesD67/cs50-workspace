import pgzrun

WIDTH = 800
HEIGHT = 600

alien = Actor('alien')
alien.pos = WIDTH / 2, HEIGHT / 2
alien.speed = 20

ball = Actor('ball')
ball.pos = 40, 40
ball.vx = 3
ball.vy = 4
lives = 3
state = "playing"

def draw():
    screen.fill("white")
    if state == "playing":
        alien.draw()
        ball.draw()
        screen.draw.text(str(lives), (10, 10), color="black")
    else:
        state == "game over"
        screen.draw.text("GAME OVER", (300, 0, 0))
        screen.fill("red")


def move_alien():
    # Move in all four directions
    if keyboard.right:
        alien.x += alien.speed
    if keyboard.left:
        alien.x -= alien.speed
    if keyboard.down:
        alien.y += alien.speed
    if keyboard.up:
        alien.y -= alien.speed

    # Stop at the edges: if we moved off screen, put the alien back on the edge
    if alien.right > WIDTH:
        alien.right = WIDTH
    if alien.left < 0:
        alien.left = 0
    if alien.bottom > HEIGHT:
        alien.bottom = HEIGHT
    if alien.top < 0:
        alien.top = 0


def move_ball():
    ball.x += ball.vx
    ball.y += ball.vy

    # Bounce off the walls by reversing the velocity
    if ball.right > WIDTH or ball.left < 0:
        ball.vx = -ball.vx
    if ball.bottom > HEIGHT or ball.top < 0:
        ball.vy = -ball.vy


def update():
    global lives
    move_alien()
    move_ball()



    # If the alien touches the ball, send the alien back to the middle
    if alien.colliderect(ball):
        alien.pos = WIDTH / 2, HEIGHT / 2
        lives = lives-1
    if state == "playing":
        move_alien()
        move_ball()
        if alien.colliderect(ball):
            alien.pos = WIDTH / 2, HEIGHT / 2
            lives -= 1
            ball.pos = 40, 40

    if lives == 0:
       print("GAME OVER")


pgzrun.go()
