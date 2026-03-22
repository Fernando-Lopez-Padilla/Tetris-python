import pygame
import sys
import random # Necesario para elegir colores al azar

# 1. Configuración inicial
pygame.init()
ANCHO_VENTANA = 400
ALTO_VENTANA = 600
pantalla = pygame.display.set_mode((ANCHO_VENTANA, ALTO_VENTANA))
pygame.display.set_caption("Tetris - Master Data Science")

# Definición de colores
NEGRO = (0, 0, 0)
COLORES = [
    (0, 255, 255),   # Cian
    (255, 255, 0),   # Amarillo
    (128, 0, 128),   # Púrpura
    (0, 255, 0),     # Verde
    (255, 0, 0),     # Rojo
    (0, 0, 255),     # Azul
    (255, 165, 0)    # Naranja
]

# Variables iniciales
pos_x = 180
pos_y = 50
color_actual = random.choice(COLORES) # Elige un color al azar de la lista
reloj = pygame.time.Clock()

# 2. El Bucle del juego
while True:
    # --- A) EVENTOS ---
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_LEFT:
                if pos_x > 0: pos_x -= 20
            if evento.key == pygame.K_RIGHT:
                if pos_x < ANCHO_VENTANA - 40: pos_x += 20

    # --- B) LÓGICA ---
    pos_y += 5  # Aumenté un poco la velocidad para que no sea aburrido
    
    # REINICIO: Si toca el suelo
    if pos_y > 560:
        pos_y = 0              # Vuelve arriba
        pos_x = 180            # Centra la pieza de nuevo
        color_actual = random.choice(COLORES) # Cambia a un color nuevo

    # --- C) DIBUJAR ---
    pantalla.fill(NEGRO)
    
    # Ahora usamos la variable color_actual en lugar de BLANCO
    pygame.draw.rect(pantalla, color_actual, [pos_x, pos_y, 40, 40])

    pygame.display.flip()
    reloj.tick(60)