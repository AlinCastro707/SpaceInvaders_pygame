import pygame
import sys
import random

# 1. Inicializar Pygame (prepara los módulos de sonido, gráficos, etc.)
pygame.init()
pygame.font.init()

fuente = pygame.font.Font(None, 36)

# 2. Configurar la pantalla (Ancho, Alto)
PANTALLA_ANCHO = 800
PANTALLA_ALTO = 600
pantalla = pygame.display.set_mode((PANTALLA_ANCHO, PANTALLA_ALTO))

# Ponerle título a la ventana
pygame.display.set_caption("Mi Primer Space Invaders")

#score
score = 0

#variables del jugador 
jugador_x = 300
jugador_y = 500
jugador_ancho = 50
jugador_alto = 50
velocidad_jugador = 3#esto es que tan rapido se movera

#variables del enemigo
enemigo_x = 375
enemigo_y = 50
enemigo_ancho = 50
enemigo_alto = 50
velocidad_enemigo = 1

#variables de la bala
bala_ancho = 5
bala_x = 0
bala_y = 0
bala_alto = 10
velocidad_bala = 7
bala_visible = False

game_over = False

# 3. El Bucle Principal del Juego (Game Loop)
ejecutando = True

while ejecutando:
    # A. Escuchar eventos (¿El usuario presionó teclas? ¿Cerró la ventana?)
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT: # Si hacen clic en la X de la ventana
            ejecutando = False
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                ejecutando = False
            if evento.key == pygame.K_SPACE:
                if bala_visible == False and game_over == False:
                    bala_visible= True
                    bala_x = jugador_x + (jugador_ancho - bala_ancho)/2
                    bala_y = jugador_y
                
    if game_over == False:                
        teclas = pygame.key.get_pressed()       
        if teclas[pygame.K_LEFT]:
            jugador_x = jugador_x - velocidad_jugador
        if teclas[pygame.K_RIGHT]:
            jugador_x = jugador_x + velocidad_jugador

        enemigo_x += velocidad_enemigo
    
    #reemplazamos la velocidad del enemigo si toca los bordes con  1 negativo para que rebote y no se salga
    #al reemplazar su valor volvemos a moverlo en la direccion contraria cada que llegue al borde, pues inidicamos que en la posicion del borde
    #su velocidad cambie, al toparse con el borde izquierdo (x<0) o derecho (x>ancho-pantalla) sumamos la velocidad para que se desplace a la izquierda
    #cuando topa con la derecha restamos su valor para que se dirija a la izquierda
        if enemigo_x < 0:
            velocidad_enemigo = velocidad_enemigo * -1
            enemigo_y = enemigo_y +40

        if enemigo_x > PANTALLA_ANCHO - enemigo_ancho:
            velocidad_enemigo = velocidad_enemigo * -1
            enemigo_y = enemigo_y + 40 #cadavez que toque el borde baja  

    jugador_bala_rect = pygame.Rect(bala_x, bala_y, bala_ancho, bala_alto)
    enemigo_rect_temp = pygame.Rect(enemigo_x, enemigo_y, enemigo_ancho, enemigo_alto)
    jugador_rect_temp = pygame.Rect(jugador_x, jugador_y, jugador_ancho, jugador_alto) 

    if bala_visible == True:
        bala_y = bala_y - velocidad_bala

        #preguntamos si chocaron
        if jugador_bala_rect.colliderect(enemigo_rect_temp):
            score = score + 10 #tambien lo puedo escribir como score += 10 )
            bala_visible = False
            enemigo_x = random.randint(0, PANTALLA_ANCHO - enemigo_ancho)
            enemigo_y = random.randint(0, PANTALLA_ALTO//2)
    if enemigo_rect_temp.colliderect(jugador_rect_temp):
        game_over = True


    if bala_y < 0 :
        bala_visible = False


    # B. Dibujar / Actualizar pantalla
    # Rellenamos la pantalla de color NEGRO (RGB: 0, 0, 0)
    pantalla.fill((0, 0, 0)) 
    #izquierda: si x es menor que 0, lo forzamos a ser 0
    if jugador_x < 0:
        jugador_x = 0
    #Definimos el color del jugador
    #Derecha: si x se pasa del borde derecho...
    #restamos el ancho del jugador para que no se esconda
    if jugador_x > PANTALLA_ANCHO - jugador_ancho:
        jugador_x = PANTALLA_ANCHO - jugador_ancho


    color_enemigo = (0, 0, 255)
    color_jugador = (255, 0, 0)
    color_bala = (0, 255, 0)
    
    #Definimos el rectangulo del jugador
    jugador_rect = pygame.Rect(jugador_x, jugador_y, jugador_ancho, jugador_alto)
    #definimos el rectangulo del enemigo
    enemigo_rect = pygame.Rect(enemigo_x, enemigo_y, enemigo_ancho, enemigo_alto)
    #Definimos el rectangulo de la bala
    bala_rect = pygame.Rect(bala_x, bala_y, bala_ancho, bala_alto) 

    texto_puntuacion = fuente.render((f"Score:{score}"), False, (255,255,255))
    pantalla.blit(texto_puntuacion, (10,10))

    if game_over == True:
        texto_over = fuente.render(("GAME OVER"), False, (255, 255, 255))
        x_centrada = (PANTALLA_ANCHO - texto_over.get_width())//2
        y_centrada = (PANTALLA_ALTO - texto_over.get_height())//2
        pantalla.blit(texto_over, (x_centrada, y_centrada))
    #Dibujamos el rectangulo en la pantalla
    pygame.draw.rect(pantalla, color_jugador, jugador_rect)
    pygame.draw.rect(pantalla, color_enemigo, enemigo_rect)
    pygame.draw.rect(pantalla, color_bala, bala_rect)            
    
    # C. Mostrar lo que dibujamos (Actualizar el frame)
    pygame.display.flip()

# Salir limpiamente
pygame.quit()
sys.exit()