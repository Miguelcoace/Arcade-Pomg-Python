import turtle
import random
# Configuración de la ventana
wn = turtle.Screen() 
wn.title("Arcade Pong") # Título de la ventana
wn.bgcolor("black") # Color de fondo
wn.setup(width=800, height=600) # Tamaño de la ventana
wn.tracer(0) # Desactivar la actualización automática de la pantalla

# Puntuaciones
score_a = turtle.Turtle()
number_a = 0 # Puntuación jugador A
score_a.speed(0) # Velocidad de la tortuga
score_a.color("white") # Color de la puntuación
score_a.penup() # No dibujar la tortuga
score_a.hideturtle() # Ocultar el cursor de la tortuga
score_a.goto(-200, 260) # Posición de la puntuación del jugador A
score_a.write(number_a, align="center", font=("Courier", 24, "normal")) # Mostrar la puntuación

score_b = turtle.Turtle()
number_b = 0 # Puntuación jugador B
score_b.speed(0) # Velocidad de la tortuga
score_b.color("white") # Color de la puntuación
score_b.penup() # No dibujar la tortuga
score_b.hideturtle() # Ocultar el cursor de la tortuga
score_b.goto(200, 260) # Posición de la puntuación del jugador B
score_b.write(number_b, align="center", font=("Courier", 24, "normal")) # Mostrar la puntuación

# Paleta A
paddle_a = turtle.Turtle()
paddle_a.speed(0) # Velocidad de la paleta
paddle_a.shape("square") # Forma de la paleta
paddle_a.color("white") # Color de la paleta
paddle_a.shapesize(stretch_wid=5, stretch_len=1) # Tamaño de la paleta
paddle_a.penup() # No dibujar la paleta
paddle_a.goto(-350, 0) # Posición inicial de la paleta A

# Paleta B
paddle_b = turtle.Turtle()
paddle_b.speed(0) # Velocidad de la paleta
paddle_b.shape("square") # Forma de la paleta
paddle_b.color("white") # Color de la paleta
paddle_b.shapesize(stretch_wid=5, stretch_len=1) # Tamaño de la paleta
paddle_b.penup() # No dibujar la paleta
paddle_b.goto(350, 0) # Posición inicial de la paleta B

# Pelota
ball = turtle.Turtle()
ball.speed(2) # Velocidad inicial de la pelota
ball.shape("square") # Forma de la pelota
ball.color("white") # Color de la pelota
ball.penup() # No dibujar la pelota
ball.goto(0, 0) # Posición inicial de la pelota
ball.dx = random.choice([-0.25, 0.25]) # Movimiento en x
ball.dy = random.choice([-0.25, 0.25]) # Movimiento en y aleatorio entre -0.25 o 0.25 solamente

# Funciones para mover las paletas
def paddle_a_up():
    y = paddle_a.ycor()
    if y < 250: # Limite superior
        y += 30 # Velocidad de la paleta
    paddle_a.sety(y)

def paddle_a_down():
    y = paddle_a.ycor()
    if y > -250: # Limite inferior
        y -= 30 # Velocidad de la paleta
    paddle_a.sety(y)

def paddle_b_up():
    y = paddle_b.ycor()
    if y < 250: # Limite superior
        y += 30 # Velocidad de la paleta
    paddle_b.sety(y)

def paddle_b_down():
    y = paddle_b.ycor()
    if y > -250: # Limite inferior
        y -= 30 # Velocidad de la paleta
    paddle_b.sety(y)

# Teclado
wn.listen() # Escuchar eventos de teclado
wn.onkeypress(paddle_a_up, "w") # Mover paleta A hacia arriba con tecla 'w'
wn.onkeypress(paddle_a_down, "s") # Mover paleta A hacia abajo con tecla 's'
wn.onkeypress(paddle_b_up, "Up") # Mover paleta B hacia arriba con tecla 'Up'
wn.onkeypress(paddle_b_down, "Down") # Mover paleta B hacia abajo con tecla 'Down'

cont = 0

# Bucle principal del juego
while True:
    wn.update()

    # Mover la pelota
    ball.setx(ball.xcor() + ball.dx) # Actualizar la posición en x
    ball.sety(ball.ycor() + ball.dy) # Actualizar la posición en y

    # Colisiones con los bordes
    if ball.ycor() > 290:
        ball.sety(290) # Limite superior
        ball.dy *= -1 # Rebote

    if ball.ycor() < -290:
        ball.sety(-290) # Limite inferior
        ball.dy *= -1 # Rebote

    # Colisiones con los bordes izquierdo y derecho
    if ball.xcor() > 390:
        ball.goto(0, 0) # Reposicionar la pelota
        ball.dx *= -1 # Cambia de dirección
        ball.dx = -0.25 # Reiniciar velocidad 
        ball.dy = random.choice([-0.25, 0.25]) # Reiniciar velocidad aleatoria
        cont = 0
        number_a += 1 # Puntuación jugador A
        score_a.clear() # Limpiar el marcador
        score_a.write(number_a, align="center", font=("Courier", 24, "normal")) # Actualizar el marcador

    if ball.xcor() < -390:
        ball.goto(0, 0) # Reposicionar la pelota
        ball.dx *= -1 # Cambia de dirección
        ball.dx = 0.25 # Reiniciar velocidad
        ball.dy = random.choice([-0.25, 0.25]) # Reiniciar velocidad aleatoria
        cont = 0
        number_b += 1 # Puntuación jugador B
        score_b.clear() # Limpiar el marcador
        score_b.write(number_b, align="center", font=("Courier", 24, "normal")) # Actualizar el marcador

    # Colisiones con las paletas
    if (340 < ball.xcor() < 350) and (paddle_b.ycor() - 50 < ball.ycor() < paddle_b.ycor() + 50):
        ball.setx(340) # Limite derecho
        ball.dx *= -1 # Rebote
        cont += 1

    if (-350 < ball.xcor() < -340) and (paddle_a.ycor() - 50 < ball.ycor() < paddle_a.ycor() + 50):
        ball.setx(-340) # Limite izquierdo
        ball.dx *= -1 # Rebote
        cont += 1
    
    # Aumentar la velocidad de la pelota cada 5 rebotes
    if cont == 5:
        ball.dx *= 1.2 # Aumentar velocidad en eje x
        ball.dy *= 1.2 # Aumentar velocidad en eje y
        cont = 0

    #Mostrar la puntuación en la ventana
    wn.title(f"Arcade Pong - Jugador A: {number_a}  Jugador B: {number_b}")


