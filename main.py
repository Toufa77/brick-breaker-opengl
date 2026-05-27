from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import random
import math

# ---------------- STATE ----------------
ball_x, ball_y = 0.0, -0.3
ball_dx, ball_dy = 0.01, 0.012

paddle_x = 0.0
score = 0
lives = 3

bricks = []
stars = []
particles = []
trail = []

ROWS = 5
COLS = 8

# ---------------- STARS ----------------
def init_stars():
    for _ in range(150):
        stars.append([random.uniform(-1,1), random.uniform(-1,1), random.random()])

def draw_stars():
    glPointSize(2)
    glBegin(GL_POINTS)
    for s in stars:
        s[1] -= 0.002
        if s[1] < -1:
            s[1] = 1
            s[0] = random.uniform(-1,1)

        brightness = 0.6 + 0.4*math.sin(s[0]*10)
        glColor3f(brightness, brightness, brightness)
        glVertex2f(s[0], s[1])
    glEnd()

# ---------------- PARTICLES ----------------
def spawn_particles(x, y, color):
    for _ in range(8):
        particles.append([x, y,
                          random.uniform(-0.02,0.02),
                          random.uniform(-0.02,0.02),
                          color])

def update_particles():
    for p in particles:
        p[0] += p[2]
        p[1] += p[3]
        p[3] -= 0.001  # gravity

def draw_particles():
    glPointSize(3)
    glBegin(GL_POINTS)
    for p in particles:
        glColor3f(*p[4])
        glVertex2f(p[0], p[1])
    glEnd()

# ---------------- BRICKS ----------------
def init_bricks():
    bricks.clear()
    for i in range(ROWS):
        for j in range(COLS):
            x = -0.85 + j * 0.23
            y = 0.75 - i * 0.15
            color = (random.random(), random.random(), random.random())
            bricks.append([x, y, 1, color])

# ---------------- DRAW ----------------
def draw_text(x,y,text):
    glColor3f(1,1,1)
    glRasterPos2f(x,y)
    for c in text:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(c))

def draw_rect(x,y,w,h,r,g,b):
    glColor3f(r,g,b)
    glBegin(GL_QUADS)
    glVertex2f(x,y)
    glVertex2f(x+w,y)
    glVertex2f(x+w,y-h)
    glVertex2f(x,y-h)
    glEnd()

def draw_circle(x,y,radius):
    glColor3f(1,1,0)
    glBegin(GL_POLYGON)
    for i in range(60):
        a = 2*math.pi*i/60
        glVertex2f(x+math.cos(a)*radius,
                   y+math.sin(a)*radius)
    glEnd()

# ---------------- BALL TRAIL ----------------
def update_trail():
    trail.append([ball_x, ball_y])
    if len(trail) > 10:
        trail.pop(0)

def draw_trail():
    glPointSize(2)
    glBegin(GL_POINTS)
    for i,t in enumerate(trail):
        glColor3f(1, 1-(i*0.08), 0)
        glVertex2f(t[0], t[1])
    glEnd()

# ---------------- RESET ----------------
def reset_ball():
    global ball_x, ball_y, ball_dx, ball_dy
    ball_x, ball_y = 0.0, -0.3
    ball_dx, ball_dy = 0.01, 0.012

# ---------------- DISPLAY ----------------
def display():
    global ball_x, ball_y, ball_dx, ball_dy
    global score, lives, paddle_x

    glClear(GL_COLOR_BUFFER_BIT)
    glLoadIdentity()

    draw_stars()
    draw_particles()
    draw_trail()

    draw_text(-0.95,0.9,f"Score: {score}")
    draw_text(-0.95,0.83,f"Lives: {lives}")

    draw_circle(ball_x, ball_y, 0.04)
    draw_rect(paddle_x-0.15, -0.9, 0.3, 0.05, 0,1,0)

    alive = 0

    for b in bricks:
        if b[2] == 1:
            alive += 1
            draw_rect(b[0], b[1], 0.2, 0.1, *b[3])

            if abs(ball_x-b[0])<0.1 and abs(ball_y-b[1])<0.1:
                b[2]=0
                ball_dy *= -1
                score += 10
                spawn_particles(b[0], b[1], b[3])

    ball_x += ball_dx
    ball_y += ball_dy

    update_trail()

    if ball_x>1 or ball_x<-1:
        ball_dx*=-1
    if ball_y>1:
        ball_dy*=-1

    if ball_y<-0.85 and abs(ball_x-paddle_x)<0.2:
        ball_dy*=-1

    if ball_y<-1:
        lives-=1
        reset_ball()

    update_particles()

    if lives<=0:
        draw_text(-0.2,0,"GAME OVER")
        glutSwapBuffers()
        return

    if alive==0:
        draw_text(-0.2,0,"YOU WIN!")
        glutSwapBuffers()
        return

    glutSwapBuffers()

# ---------------- INPUT ----------------
def keyboard(key,x,y):
    global paddle_x
    if key==b'a': paddle_x-=0.12
    if key==b'd': paddle_x+=0.12

def update(v):
    glutPostRedisplay()
    glutTimerFunc(16, update, 0)

# ---------------- INIT ----------------
glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
glutInitWindowSize(800,600)
glutCreateWindow(b" BRICK BREAKER")

init_bricks()
init_stars()

glutDisplayFunc(display)
glutKeyboardFunc(keyboard)
glutTimerFunc(16, update, 0)

glutMainLoop()