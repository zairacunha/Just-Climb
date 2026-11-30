import pygame

from config import (
    ANCHO,
    ALTO,
    FPS,
    ALTURA_POR_PISO,
)

from audio import (
    cargar_sonidos,
    iniciar_musica,
    detener_musica,
    reproducir_efecto,
)

from recursos import (
    cargar_panel_hud,
    cargar_sprites,
    cargar_fuentes,
)

from db import (
    preparar_base_datos,
    guardar_puntaje,
    obtener_mejores_puntajes,
)

from escenario import nuevo_estado_partida
from partida import actualizar_partida, activar_poderes

from pantallas import (
    dibujar_menu,
    dibujar_ayuda,
    dibujar_partida,
    dibujar_pausa,
    dibujar_fin,
    dibujar_ranking,
    crear_fondos_parallax,
)


def main():
    """Inicia Pygame y administra menú, partida, ayuda y ranking."""
    pygame.init()
    sonidos = cargar_sonidos()
    iniciar_musica(sonidos)
    # SCALED agranda la imagen al tamaño de la ventana sin cambiar la lógica:
    # el juego sigue dibujando en 800x600 y el mouse se convierte solo.
    # RESIZABLE permite agrandar o maximizar la ventana.
    pantalla = pygame.display.set_mode((ANCHO, ALTO), pygame.SCALED | pygame.RESIZABLE)
    fondos = crear_fondos_parallax()
    pygame.display.set_caption("JUST CLIMB — prototipo")
    reloj = pygame.time.Clock()
    textura_hud = cargar_panel_hud()
    sprites = cargar_sprites()

    fuentes = cargar_fuentes()

    # La tabla se crea al iniciar, aunque el jugador todavía no haya terminado
    # una partida. Así la pantalla de ranking puede abrirse sin errores.
    preparar_base_datos()

    pantalla_actual = "menu"
    seleccion_menu = 0
    estado = nuevo_estado_partida()
    nombre_jugador = ""
    nombre_guardado = False
    ranking = obtener_mejores_puntajes()
    corriendo = True

    while corriendo:
        reloj.tick(FPS)
        ahora = pygame.time.get_ticks()
        teclas = pygame.key.get_pressed()
        salto_presionado = False

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                corriendo = False

            elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_F11:
                # F11 alterna pantalla completa en cualquier pantalla.
                pygame.display.toggle_fullscreen()

            elif evento.type == pygame.KEYDOWN:

                if pantalla_actual == "menu":
                    if evento.key in (pygame.K_UP, pygame.K_w):
                        seleccion_menu = (seleccion_menu - 1) % 4
                    elif evento.key in (pygame.K_DOWN, pygame.K_s):
                        seleccion_menu = (seleccion_menu + 1) % 4
                    elif evento.key in (pygame.K_RETURN, pygame.K_SPACE):
                        if seleccion_menu == 0:
                            estado = nuevo_estado_partida()
                            pantalla_actual = "juego"
                            iniciar_musica(sonidos)
                        elif seleccion_menu == 1:
                            ranking = obtener_mejores_puntajes()
                            pantalla_actual = "ranking"
                        elif seleccion_menu == 2:
                            pantalla_actual = "ayuda"
                        else:
                            corriendo = False

                elif pantalla_actual == "ayuda":
                    if evento.key in (pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_SPACE):
                        pantalla_actual = "menu"

                elif pantalla_actual == "ranking":
                    if evento.key in (pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_SPACE):
                        pantalla_actual = "menu"


                elif pantalla_actual == "juego":
                    if evento.key in (pygame.K_p, pygame.K_ESCAPE):
                        estado["pausa_inicio_ms"] = ahora
                        pantalla_actual = "pausa"
                    elif evento.key == pygame.K_SPACE:
                        salto_presionado = True
                    else:
                        activar_poderes(estado, evento, ahora)

                elif pantalla_actual == "pausa":
                    if evento.key in (pygame.K_p, pygame.K_ESCAPE):
                        duracion_pausa = ahora - estado["pausa_inicio_ms"]

                        estado["escudo_hasta"] += duracion_pausa
                        estado["salto_alto_hasta"] += duracion_pausa
                        estado["tiempo_detenido_hasta"] += duracion_pausa
                        estado["invulnerable_hasta"] += duracion_pausa
                        estado["proximo_enemigo_ms"] += duracion_pausa

                        estado["pausa_inicio_ms"] = 0
                        pantalla_actual = "juego"

                elif pantalla_actual == "ingreso_nombre":
                    if evento.key == pygame.K_RETURN:
                        guardar_puntaje(nombre_jugador, estado["puntaje"],
                                        int(estado["altura_maxima"] / ALTURA_POR_PISO))
                        nombre_guardado = True
                        ranking = obtener_mejores_puntajes()
                        pantalla_actual = "resultado"
                    elif evento.key == pygame.K_BACKSPACE:
                        nombre_jugador = nombre_jugador[:-1]
                    elif evento.unicode and evento.unicode.isprintable() and len(nombre_jugador) < 20:
                        nombre_jugador += evento.unicode

                elif pantalla_actual == "resultado":
                    if evento.key == pygame.K_r:
                        estado = nuevo_estado_partida()
                        nombre_jugador = ""
                        nombre_guardado = False
                        pantalla_actual = "juego"
                        iniciar_musica(sonidos)
                    elif evento.key == pygame.K_m:
                        pantalla_actual = "menu"
                        iniciar_musica(sonidos)

            elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if pantalla_actual == "menu":
                    botones = [
                                pygame.Rect(ANCHO // 2 - 150, 235 + i * 68, 300, 50)
                                for i in range(4)
                            ]
                    for indice, rect in enumerate(botones):
                        if rect.collidepoint(evento.pos):
                            if indice == 0:
                                estado = nuevo_estado_partida()
                                pantalla_actual = "juego"
                                iniciar_musica(sonidos)
                            elif indice == 1:
                                ranking = obtener_mejores_puntajes()
                                pantalla_actual = "ranking"
                            elif indice == 2:
                                pantalla_actual = "ayuda"
                            else:
                                corriendo = False

        # Actualizar el juego solo cuando está en curso.
        if pantalla_actual == "juego":
            actualizar_partida(estado, teclas, salto_presionado, ahora, sonidos)
            if estado["vidas"] <= 0 or estado["victoria"] or estado["motivo_fin"] == "Caíste fuera del edificio.":
                detener_musica()

                if estado["victoria"]:
                    pantalla_actual = "ingreso_nombre"
                else:
                    reproducir_efecto(sonidos, "game_over")
                    pantalla_actual = "resultado"

        # Dibujar la pantalla actual.
        if pantalla_actual == "menu":
            dibujar_menu(pantalla, fuentes, seleccion_menu, fondos)
        elif pantalla_actual == "ayuda":
            dibujar_ayuda(pantalla, fuentes, fondos)
        elif pantalla_actual == "juego":
            dibujar_partida(pantalla, fuentes, estado, ahora, textura_hud, sprites, fondos)
        elif pantalla_actual == "pausa":
            dibujar_pausa(pantalla, fuentes, estado, ahora, textura_hud, sprites, fondos)
        elif pantalla_actual == "ingreso_nombre":
            dibujar_fin(pantalla, fuentes, estado, ranking, nombre_jugador, True, fondos)
        elif pantalla_actual == "resultado":
            dibujar_fin(pantalla, fuentes, estado, ranking, nombre_jugador, False, fondos)
        elif pantalla_actual == "ranking":
            dibujar_ranking(pantalla, fuentes, ranking, fondos)

        pygame.display.flip()

    pygame.quit()


# ============================================================================
# 8. PUNTO DE ENTRADA DEL PROGRAMA
# ============================================================================

if __name__ == "__main__":
    main()
