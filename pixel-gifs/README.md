# Pixel GIF Lab

GIFs animados en pixel art generados 100% con Python y Pillow. Sin programas de diseño, sin After Effects. Solo código.

![demo](demo.gif)

## Cómo funciona

- **El personaje es un mapa de texto.** Cada `X` de una lista de strings se convierte en un cuadrado de color. El degradado se calcula según la posición diagonal de cada píxel dentro del cuerpo.
- **La tipografía también es código.** Fuente pixelada 5×7 definida como patrones de bits, sin ficheros de fuente.
- **La voltereta** es una rotación incremental del sprite, unos grados por frame hasta completar 360°.
- **El salto** es una función seno. Matemática de instituto dibujando el arco, sin motor de física.
- **Squash & stretch**: el sprite se aplasta al tocar el suelo y se estira al despegar, con una pausa de 3 frames en el rebote. Principios clásicos de animación aplicados con dos `resize`.
- **El bucle es invisible** porque el personaje entra y sale completamente de pantalla, y el confetti usa una semilla fija (`random.seed`) para caer idéntico en cada ciclo.

## Uso

```bash
pip install pillow
python voltereta.py
```

Genera el GIF en el directorio de salida configurado en la última línea del script. Personaje, colores, texto y velocidad se editan directamente en las constantes del principio del archivo.

## Stack

Python 3 · Pillow · nada más

---

Hecho como práctica de programación creativa durante el IBM Generative AI Engineering Professional Certificate.
