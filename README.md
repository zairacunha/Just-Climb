# 👻 JUST CLIMB

Juego 2D de plataformas con temática de horror, desarrollado en Python con
Pygame para el proyecto individual de la materia Software Factory II.

## Descripción

En JUST CLIMB, el jugador controla a un experimento creado en un laboratorio
clandestino. La partida comienza en el subsuelo de un viejo edificio, ubicado en
el piso 0.

El objetivo es escapar del edificio subiendo por plataformas que aparecen
aleatoriamente. Durante el recorrido, el jugador debe esquivar monstruos y
objetos peligrosos que caen desde las partes superiores.

También puede recolectar frascos para sumar puntos y conseguir power-ups con
habilidades especiales.

La partida termina si el jugador pierde sus 3 vidas o si realiza un salto
incorrecto y cae nuevamente hasta el piso 0. Si logra llegar hasta la cima sin
caer y sin perder todas sus vidas, gana y escapa del edificio.

## ⬇️ Descargar el juego (Windows)

[![Descargar JustClimb.exe](https://img.shields.io/badge/Descargar-JustClimb.exe-c0392b?style=for-the-badge&logo=windows)](https://github.com/zairacunha/Just-Climb/releases/latest/download/JustClimb.exe)

1. Descargá [**JustClimb.exe**](https://github.com/zairacunha/Just-Climb/releases/latest/download/JustClimb.exe) (unos 17 MB). Todas las versiones están en [Releases](https://github.com/zairacunha/Just-Climb/releases).
2. Copialo a una carpeta común, por ejemplo el Escritorio. No lo pongas en
   `C:\Archivos de programa`, porque Windows no deja guardar el ranking ahí.
3. Abrilo con doble clic. No hace falta instalar Python.

> Windows puede mostrar el aviso "Windows protegió su PC", porque el ejecutable
> no está firmado. Hacé clic en **Más información** → **Ejecutar de todas formas**.

El ranking se guarda en `database\ranking.db`, junto al `.exe`.

## Cómo jugar

1. Ejecutar el juego.
2. En la pantalla de inicio, seleccionar **Escape** para comenzar.
3. Seleccionar **Help** para consultar los controles y los power-ups.
4. Seleccionar **Give Up** para salir del juego.
5. Usar la flecha izquierda para moverse hacia la izquierda.
6. Usar la flecha derecha para moverse hacia la derecha.
7. Presionar la barra espaciadora para saltar.
8. Esquivar los monstruos y los objetos peligrosos.
9. Recolectar los frascos para aumentar el puntaje.
10. Utilizar los power-ups para obtener ventajas.
11. Llegar hasta la cima del edificio para ganar.

## Controles

### Durante la partida

| Acción | Control |
|---|---|
| Moverse hacia la izquierda | A / Flecha izquierda |
| Moverse hacia la derecha | D / Flecha derecha |
| Saltar | Barra espaciadora |
| Pausar o reanudar | P / ESC |
| Usar Time Control | R |
| Usar Get Me Out Of Here | T |
| Pantalla completa | F11 |

### Menús y otras pantallas

| Acción | Control |
|---|---|
| Seleccionar una opción | Mouse o flechas arriba/abajo o W/S |
| Confirmar una opción | Mouse / Enter / Barra espaciadora |
| Volver al menú desde Ayuda o Ranking | ESC / Enter / Barra espaciadora |
| Escribir el nombre al ganar | Teclas de escritura |
| Borrar un carácter del nombre | Backspace |
| Confirmar el nombre | Enter |
| Volver a jugar desde la pantalla de resultado | R |
| Volver al menú desde la pantalla de resultado | M |

> La ventana se puede agrandar o maximizar: el juego se escala sin deformarse.

## Power-ups

| Power-up | Efecto | Restricción |
|---|---|---|
| **Not This Time** | Protege del daño de monstruos y objetos. | Dura 10 segundos y no protege contra caídas. |
| **Super Bunny Jump** | Permite saltar más alto de lo normal. | Dura 5 minutos. |
| **A Second Chance** | Otorga una vida extra. | Solo aparece una vez. |
| **Time Control** | Permite detener el tiempo del juego. | Solo puede utilizarse una vez. |
| **Get Me Out Of Here** | Teletransporta al jugador hacia otra plataforma. | Solo puede utilizarse una vez. |

## Condiciones de la partida

### Game Over

La partida termina en cualquiera de estas situaciones:

- El jugador pierde sus 3 vidas por recibir daño.
- El jugador realiza un salto incorrecto y cae hasta el piso 0.

### Victoria

El jugador gana cuando llega hasta la cima del edificio sin caer y sin perder
todas sus vidas.

## Funcionalidades

- [x] Pantalla de inicio con las opciones `Escape`, `Help` y `Give Up`
- [x] Pantalla de ayuda con controles y power-ups
- [x] Movimiento horizontal del personaje
- [x] Salto con la barra espaciadora
- [x] Plataformas generadas aleatoriamente
- [x] Monstruos y objetos peligrosos
- [x] Sistema de 3 vidas
- [x] Recolección de frascos
- [x] Sistema de puntaje
- [x] Power-up `Not This Time`
- [x] Power-up `Super Bunny Jump`
- [x] Power-up `A Second Chance`
- [x] Power-up `Time Control`
- [x] Power-up `Get Me Out Of Here`
- [x] HUD con puntaje, vidas y piso actual
- [x] Pantalla de Game Over
- [x] Pantalla de victoria
- [x] Solicitud del nombre del jugador al finalizar
- [x] Ranking con los 5 mejores puntajes
- [x] Guardado de puntajes en SQLite
- [x] Opción de volver a jugar o salir

> Las funcionalidades se irán verificando y ajustando a medida que avance la
> implementación del juego.

## Capturas de pantalla

### Menú principal

![Menú principal de Just Climb](docs/screenshots/menu.png)

### Gameplay

![Partida en Just Climb](docs/screenshots/gameplay.png)

### Ranking

![Ranking de Just Climb](docs/screenshots/ranking.png)

## Cómo ejecutar

### Requisitos previos

- Python 3.8 o superior.
- Pygame.
- Git.

### Clonar el repositorio

```bash
git clone git@github.com:zairacunha/Just-Climb.git
cd Just-Climb
```

### Instalar dependencias y jugar

```bash
python -m pip install -r requirements.txt
python src/main.py
```

### Generar el ejecutable (.exe) para Windows

En Windows, desde la raíz del repositorio:

```bat
build_exe.bat
```

El script instala PyInstaller y genera `dist\JustClimb.exe`, con todas las
imágenes, sonidos y la fuente incluidos dentro del ejecutable. El ranking se
guarda en `database\ranking.db`, junto al `.exe`.

> PyInstaller no puede generar un `.exe` desde Mac o Linux. Si no tenés Windows,
> el repositorio lo genera solo con **GitHub Actions** en cada push a `main`:
> entrá a la pestaña **Actions**, abrí la última ejecución de "Generar .exe" y
> descargá el artefacto `JustClimb-windows`.

Para publicar una versión nueva del juego, creá un **Release** en GitHub
(pestaña *Releases* → *Draft a new release*) y adjuntá el `.exe` con el nombre
`JustClimb.exe`. El enlace de descarga de arriba apunta siempre a la última
versión publicada.

Para probarlo, copiá `JustClimb.exe` a una carpeta fuera del repositorio (por
ejemplo, el Escritorio) y abrilo con doble clic. No lo pongas en
`C:\Archivos de programa`, porque Windows no deja escribir el ranking ahí.

## Créditos y licencias

### Recursos gráficos

- **Sci-Fi Labs Cyborg Platformer:** encargado a aimen23b y distribuido por [Foozle](https://www.foozle.io/). [Licencia CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- **1-Bit Platformer Pack:** creado y distribuido por [Kenney](https://www.kenney.nl/). Se utilizan sprites del jugador, enemigo, plataforma y power-up. [Licencia CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- **Life Milestone Icons:** creado por Marcus Huang. [Licencia CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- **Pixel Art Potion Pack - Animated:** creado por karsiori. [Fuente original](https://karsiori.itch.io/pixel-art-potion-pack-animated). [Licencia CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- **SpritePilot Creatures Pack:** creado por [SpritePilot](https://spritepilot.com/free-game-assets/). Se utiliza el sprite animado del murciélago. [Licencia CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- **SpritePilot Magic & Projectiles Pack:** creado por [SpritePilot](https://spritepilot.com/free-game-assets/). Se utilizan los efectos de escudo y portal. [Licencia CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- **Fantasy UI Borders:** creado y distribuido por [Kenney](https://www.kenney.nl/). [Licencia CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- **Wingboots:** creado por Spring Spring / Julie Damsgaard. [Fuente original](https://opengameart.org/content/wingboots). [Licencia CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).

### Tipografía

- **Kenney Pixel:** creada y distribuida por [Kenney](https://www.kenney.nl/). [Licencia CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).

### Audio

Los efectos de sonido y la música se obtuvieron de [Freesound](https://freesound.org/).

- **Choque:** [Retro video game sfx - Ouch](https://freesound.org/people/OwlStorm/sounds/404747/) — OwlStorm (Ashe Kirk). [Licencia CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- **Game Over:** [Lose_C_04](https://freesound.org/people/cabled_mess/sounds/350988/) — cabled_mess. [Licencia CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- **Música:** [In game #2](https://freesound.org/people/BloodPixelHero/sounds/583869/) — BloodPixelHero. [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
  - El archivo original se comprimió con Audacity para reducir su tamaño de 25,7 MB a 1,79 MB.
  - Se mantiene la atribución a BloodPixelHero y el enlace a la fuente original.
- **Punto:** [pickup_item_pop_effect](https://freesound.org/people/LSpec/sounds/868506/) — LSpec. [Licencia CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).

## Estado del proyecto

🔨 En desarrollo

## Autor

Zaira Cunha da Silva - @zairacunha
