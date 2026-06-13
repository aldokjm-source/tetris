import pygame
import random
import sys


pygame.init()

ANCHO = 600
ALTO = 400
TAMANO_CELDA = 20

ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Snake")

NEGRO = (0, 0, 0)
VERDE = (0, 200, 0)
VERDE_CLARO = (0, 255, 0)
ROJO = (200, 0, 0)
BLANCO = (255, 255, 255)
GRIS = (40, 40, 40)

reloj = pygame.time.Clock()
VELOCIDAD_INICIAL = 10

fuente = pygame.font.SysFont("Times new Roman", 30)
fuente_grande = pygame.font.SysFont("Times new Roman", 50, bold=True)


def dibujar_grid():
    for x in range(0, ANCHO, TAMANO_CELDA):
        pygame.draw.line(ventana, GRIS, (x, 0), (x, ALTO))
    for y in range(0, ALTO, TAMANO_CELDA):
        pygame.draw.line(ventana, GRIS, (0, y), (ANCHO, y))


def generar_comida(serpiente):
    while True:
        pos = (
            random.randrange(0, ANCHO, TAMANO_CELDA),
            random.randrange(0, ALTO, TAMANO_CELDA),
        )
        if pos not in serpiente:
            return pos


def dibujar_texto_centrado(texto, fuente_usar, color, y):
    superficie = fuente_usar.render(texto, True, color)
    rect = superficie.get_rect(center=(ANCHO // 2, y))
    ventana.blit(superficie, rect)


def mostrar_pantalla_inicio():
    ventana.fill(NEGRO)
    dibujar_texto_centrado("SNAKE", fuente_grande, VERDE_CLARO, ALTO // 2 - 60)
    dibujar_texto_centrado("Usa las flechas para moverte", fuente, BLANCO, ALTO // 2)
    dibujar_texto_centrado("Presiona ESPACIO para empezar", fuente, BLANCO, ALTO // 2 + 40)
    pygame.display.update()

    esperando = True
    while esperando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE:
                    esperando = False
        reloj.tick(15)


def mostrar_pantalla_fin(puntaje):
    ventana.fill(NEGRO)
    dibujar_texto_centrado("¡Game Over!", fuente_grande, ROJO, ALTO // 2 - 60)
    dibujar_texto_centrado(f"Puntaje: {puntaje}", fuente, BLANCO, ALTO // 2)
    dibujar_texto_centrado("Presiona ESPACIO para reiniciar o ESC para salir", fuente, BLANCO, ALTO // 2 + 40)
    pygame.display.update()

    esperando = True
    while esperando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE:
                    return True
                if evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
        reloj.tick(15)


def jugar():
    x = ANCHO // 2
    y = ALTO // 2
    serpiente = [
        (x - 2 * TAMANO_CELDA, y),
        (x - TAMANO_CELDA, y),
        (x, y),
    ]
    direccion = (TAMANO_CELDA, 0)  
    direccion_pendiente = direccion

    comida = generar_comida(serpiente)
    puntaje = 0
    velocidad = VELOCIDAD_INICIAL

    corriendo = True
    while corriendo:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key in (pygame.K_UP, pygame.K_w) and direccion != (0, TAMANO_CELDA):
                    direccion_pendiente = (0, -TAMANO_CELDA)
                elif evento.key in (pygame.K_DOWN, pygame.K_s) and direccion != (0, -TAMANO_CELDA):
                    direccion_pendiente = (0, TAMANO_CELDA)
                elif evento.key in (pygame.K_LEFT, pygame.K_a) and direccion != (TAMANO_CELDA, 0):
                    direccion_pendiente = (-TAMANO_CELDA, 0)
                elif evento.key in (pygame.K_RIGHT, pygame.K_d) and direccion != (-TAMANO_CELDA, 0):
                    direccion_pendiente = (TAMANO_CELDA, 0)
                elif evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

        direccion = direccion_pendiente

        cabeza_x, cabeza_y = serpiente[-1]
        nueva_cabeza = (cabeza_x + direccion[0], cabeza_y + direccion[1])

        if (
            nueva_cabeza[0] < 0
            or nueva_cabeza[0] >= ANCHO
            or nueva_cabeza[1] < 0
            or nueva_cabeza[1] >= ALTO
        ):
            corriendo = False
            break

        if nueva_cabeza in serpiente:
            corriendo = False
            break

        serpiente.append(nueva_cabeza)

        if nueva_cabeza == comida:
            puntaje += 1
            comida = generar_comida(serpiente)
            if puntaje % 5 == 0 and velocidad < 20:
                velocidad += 1
        else:
            serpiente.pop(0) 

        ventana.fill(NEGRO)
        dibujar_grid()

      
        pygame.draw.rect(
            ventana, ROJO, (comida[0], comida[1], TAMANO_CELDA, TAMANO_CELDA)
        )

        for i, segmento in enumerate(serpiente):
            color = VERDE_CLARO if i == len(serpiente) - 1 else VERDE
            pygame.draw.rect(
                ventana, color, (segmento[0], segmento[1], TAMANO_CELDA, TAMANO_CELDA)
            )
            pygame.draw.rect(
                ventana, NEGRO, (segmento[0], segmento[1], TAMANO_CELDA, TAMANO_CELDA), 1
            )

        texto_puntaje = fuente.render(f"Puntaje: {puntaje}", True, BLANCO)
        ventana.blit(texto_puntaje, (10, 10))

        pygame.display.update()
        reloj.tick(velocidad)

    return puntaje


def main():
    mostrar_pantalla_inicio()
    while True:
        puntaje = jugar()
        reiniciar = mostrar_pantalla_fin(puntaje)
        if not reiniciar:
            break


if __name__ == "__main__":
    main()