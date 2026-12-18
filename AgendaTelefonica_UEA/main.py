"""Agenda telefónica de consola para la práctica de Estructura de Datos."""

import numpy as np


CAPACIDAD_MAXIMA = 100


class Contacto:
    """Cada instancia representa un registro con seis campos."""

    def __init__(
        self,
        nombres: str,
        telefono: str,
        correo: str,
        categoria: str,
        edad: int,
        favorito: bool,
    ):
        self.__nombres = nombres
        self.__telefono = telefono  # El texto conserva los ceros iniciales.
        self.__correo = correo
        self.__categoria = categoria
        self.__edad = edad
        self.__favorito = favorito

    @property
    def nombres(self):
        return self.__nombres

    @property
    def telefono(self):
        return self.__telefono

    @property
    def correo(self):
        return self.__correo

    @property
    def categoria(self):
        return self.__categoria

    @property
    def edad(self):
        return self.__edad

    @property
    def favorito(self):
        return self.__favorito


def leer_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("Escriba un texto que no esté vacío.")


def leer_telefono():
    while True:
        telefono = input("Número telefónico: ").strip()
        if telefono.isascii() and telefono.isdigit():
            return telefono
        print("Teléfono inválido. Escriba solo dígitos del 0 al 9.")


def correo_valido(correo):
    if correo.count("@") != 1 or ".." in correo:
        return False

    posicion = correo.index("@")
    usuario = correo[:posicion]
    dominio = correo[posicion + 1:]
    if not usuario or usuario.startswith(".") or usuario.endswith("."):
        return False

    ultimo_punto = dominio.rfind(".")
    if ultimo_punto < 1 or not dominio[0].isalnum():
        return False
    extension = dominio[ultimo_punto + 1:]
    if len(extension) < 2 or not extension.isalpha():
        return False

    for caracter in usuario:
        if not caracter.isalnum() and caracter not in "._+-":
            return False
    for caracter in dominio:
        if not caracter.isalnum() and caracter not in ".-":
            return False
    return ".-" not in dominio and "-." not in dominio


def leer_correo():
    while True:
        correo = input("Correo electrónico: ").strip()
        if correo_valido(correo):
            return correo
        print("Correo inválido. Ejemplo de formato válido: nombre@ejemplo.com")


def leer_categoria():
    print("1. Familia.\n2. Trabajo.\n3. Otro.")
    while True:
        opcion = input("Categoría (1-3): ").strip()
        if opcion == "1":
            return "Familia"
        elif opcion == "2":
            return "Trabajo"
        elif opcion == "3":
            return "Otro"
        print("Categoría inválida. Seleccione 1, 2 o 3.")


def leer_edad():
    while True:
        texto = input("Edad en años: ").strip()
        try:
            edad = int(texto)  # input devuelve texto y la edad debe ser entera.
        except ValueError:
            print("Edad inválida. Escriba un número entero, sin decimales.")
            continue
        if edad >= 0 and texto.isdecimal():
            return edad
        print("Edad inválida. Use solo dígitos y un valor mayor o igual a cero.")


def leer_favorito():
    while True:
        respuesta = input("¿Es favorito? (S/N): ").strip().upper()
        # En Python un carácter es un str de longitud 1.
        if respuesta == "S" or respuesta == "N":
            return respuesta == "S"  # La comparación produce un bool.
        print("Respuesta inválida. Escriba S o N.")


def imprimir_fila(categoria, favoritos, no_favoritos):
    total = favoritos + no_favoritos
    print(f"{categoria:<12}{favoritos:>12}{no_favoritos:>16}{total:>8}")


class AgendaTelefonica:
    """Administra el vector y la cantidad de posiciones ocupadas."""

    def __init__(self):
        self.__contactos = np.empty(CAPACIDAD_MAXIMA, dtype=object)
        self.__cantidad = 0

    def registrar_contacto(self):
        if self.__cantidad >= CAPACIDAD_MAXIMA:
            print(f"Agenda llena. Capacidad máxima de {CAPACIDAD_MAXIMA} contactos.")
            return

        print("\nREGISTRAR CONTACTO")
        nombres = leer_texto("Nombres: ")
        telefono = leer_telefono()
        correo = leer_correo()
        categoria = leer_categoria()
        edad = leer_edad()
        favorito = leer_favorito()

        # La cantidad también indica el índice de la primera posición libre.
        contacto = Contacto(nombres, telefono, correo, categoria, edad, favorito)
        self.__contactos[self.__cantidad] = contacto
        self.__cantidad += 1
        print("Contacto registrado correctamente.")

    def __mostrar_contacto(self, indice):
        contacto = self.__contactos[indice]
        print(f"\nContacto {indice + 1}")
        print(f"  Nombres            {contacto.nombres}")
        print(f"  Número telefónico  {contacto.telefono}")
        print(f"  Correo electrónico {contacto.correo}")
        print(f"  Categoría          {contacto.categoria}")
        print(f"  Edad               {contacto.edad}")
        print(f"  Favorito           {'Sí' if contacto.favorito else 'No'}")

    def visualizar_contactos(self):
        if self.__cantidad == 0:
            print("La agenda está vacía.")
            return

        print("\nCONTACTOS REGISTRADOS")
        for indice in range(self.__cantidad):
            self.__mostrar_contacto(indice)

    def consultar_contacto(self):
        if self.__cantidad == 0:
            print("La agenda está vacía.")
            return

        print("\nCONSULTAR CONTACTO")
        criterio = leer_texto("Nombre o parte del nombre: ").lower()
        coincidencias = 0
        for indice in range(self.__cantidad):
            contacto = self.__contactos[indice]
            if criterio in contacto.nombres.lower():
                self.__mostrar_contacto(indice)
                coincidencias += 1

        if coincidencias == 0:
            print("No se encontraron coincidencias.")

    def generar_matriz(self):
        # Cada reporte comienza en cero para contar cada contacto una sola vez.
        matriz = np.zeros((3, 2), dtype=int)
        for indice in range(self.__cantidad):
            contacto = self.__contactos[indice]
            if contacto.categoria == "Familia":
                fila = 0
            elif contacto.categoria == "Trabajo":
                fila = 1
            else:  # Otro
                fila = 2

            columna = 0 if contacto.favorito else 1
            matriz[fila, columna] += 1
        return matriz

    def mostrar_reporte(self):
        matriz = self.generar_matriz()
        favoritos = 0
        no_favoritos = 0
        for fila in range(3):
            favoritos += int(matriz[fila, 0])
            no_favoritos += int(matriz[fila, 1])

        total = favoritos + no_favoritos
        porcentaje = 0.0
        if total > 0:
            porcentaje = favoritos * 100.0 / total  # El resultado es float.

        print("\nREPORTE DE RESUMEN")
        print(f"{'Categoría':<12}{'Favoritos':>12}{'No favoritos':>16}{'Total':>8}")
        print("-" * 48)
        imprimir_fila("Familia", matriz[0, 0], matriz[0, 1])
        imprimir_fila("Trabajo", matriz[1, 0], matriz[1, 1])
        imprimir_fila("Otro", matriz[2, 0], matriz[2, 1])
        print("-" * 48)
        imprimir_fila("Total", favoritos, no_favoritos)
        print(f"\nTotal de contactos: {total}")
        print(f"Total de favoritos: {favoritos}")
        print(f"Total de no favoritos: {no_favoritos}")
        print(f"Porcentaje de favoritos: {porcentaje:.2f}%")


def main():
    agenda = AgendaTelefonica()
    while True:
        print("\nAGENDA TELEFÓNICA | UEA")
        print("1. Registrar contacto.")
        print("2. Visualizar contactos.")
        print("3. Consultar contacto.")
        print("4. Mostrar reporte de resumen.")
        print("5. Salir.")
        opcion = input("Seleccione una opción (1-5): ").strip()

        if opcion == "1":
            agenda.registrar_contacto()
        elif opcion == "2":
            agenda.visualizar_contactos()
        elif opcion == "3":
            agenda.consultar_contacto()
        elif opcion == "4":
            agenda.mostrar_reporte()
        elif opcion == "5":
            print("Agenda cerrada. Hasta pronto.")
            break
        else:
            print("Opción inválida. Seleccione un número del 1 al 5.")


if __name__ == "__main__":
    main()
