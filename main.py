"""Un juego sencillo para practicar Python desde la terminal."""

import random


def jugar():
    """Juega una ronda con siete intentos para adivinar un número."""
    secreto = random.randint(1, 100)
    intentos = 7
    print("\nEstoy pensando en un número del 1 al 100.")
    print("Tienes 7 intentos. Escribe salir para terminar.")

    while intentos > 0:
        respuesta = input(f"\nTe quedan {intentos} intentos. Tu número: ").strip()
        if respuesta.lower() == "salir":
            return False
        try:
            numero = int(respuesta)
        except ValueError:
            print("Escribe un número entero.")
            continue
        if not 1 <= numero <= 100:
            print("El número debe estar entre 1 y 100.")
            continue

        intentos -= 1
        if numero == secreto:
            print("¡Acertaste! Ganaste :D")
            return True
        if numero < secreto:
            print("El número secreto es mayor.")
        else:
            print("El número secreto es menor.")

    print(f"Se acabaron los intentos. El número era {secreto}.")
    return True


def main():
    print("=== Adivina el número ===")
    try:
        while jugar():
            if input("\n¿Otra partida? (s/n): ").strip().lower() != "s":
                break
    except (KeyboardInterrupt, EOFError):
        print()
    print("¡Hasta luego!")


if __name__ == "__main__":
    main()
