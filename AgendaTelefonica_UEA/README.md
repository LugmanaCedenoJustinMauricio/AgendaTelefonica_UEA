# Agenda telefónica UEA

Aplicación de consola en español para registrar personas, consultar sus datos y contar los contactos favoritos por categoría. Cada sesión empieza con la agenda vacía y termina al elegir **5. Salir**.

Universidad Estatal Amazónica · Tecnologías de la Información · Tercer nivel  
Estructura de Datos · Unidad I · Práctica experimental individual n.º 1 · Opción A

## Objetivo

Aplicar los tipos de datos, las conversiones y el encapsulamiento al registro de contactos. Usar un vector para conservarlos durante la sesión y una matriz para resumirlos por categoría y condición de favorito.

## Instalación en Ubuntu

Se requiere Python 3 con el módulo `venv` y `pip`. NumPy es la única dependencia externa. El proyecto se probó en Ubuntu 26.04.1 LTS con Python 3.14.4 y NumPy 2.5.5.

Abre la carpeta que contiene `main.py` en Visual Studio Code. En **Terminal → Nueva terminal**, comprueba la versión de Python, crea el entorno local e instala la dependencia. Este paso se realiza una vez en una copia nueva del proyecto.

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Ejecución

Si acabas de instalar la dependencia, ejecuta `python main.py`. En una terminal nueva, activa primero el entorno existente.

```bash
source .venv/bin/activate
python main.py
```

También puedes ejecutar `.venv/bin/python main.py` directamente. Si usas el botón de ejecución de la extensión de Python en VS Code, selecciona `.venv/bin/python` como intérprete. Al terminar puedes desactivar el entorno con `deactivate`.

## Menú

| Opción | Función |
| --- | --- |
| 1. Registrar contacto. | Pide los seis datos y confirma el registro cuando todos son válidos. |
| 2. Visualizar contactos. | Muestra las fichas en orden de registro o avisa que la agenda está vacía. |
| 3. Consultar contacto. | Busca un fragmento del nombre y muestra todas las coincidencias. |
| 4. Mostrar reporte de resumen. | Presenta la matriz, los totales y el porcentaje de favoritos con dos decimales. |
| 5. Salir. | Cierra el programa y libera los datos de la sesión. |

## Datos y conversiones

Cada instancia de `Contacto` agrupa exactamente seis campos. Las anotaciones del constructor indican los tipos esperados. Las funciones de lectura validan y convierten las entradas antes de crear el objeto.

| Campo | Tipo almacenado | Regla de entrada |
| --- | --- | --- |
| Nombres | `str` | Se quitan los espacios de los extremos y se exige contenido. |
| Teléfono | `str` | Se exige al menos un dígito y solo se admiten cifras del 0 al 9. El texto conserva ceros iniciales como los de `0003004`. |
| Correo electrónico | `str` | Se comprueban el usuario, una sola arroba, el dominio y una extensión de al menos dos letras. Se rechazan espacios internos y puntos consecutivos. |
| Categoría | `str` | Las opciones 1, 2 y 3 guardan Familia, Trabajo y Otro, respectivamente. |
| Edad | `int` | Se acepta un entero desde cero. `int(texto)` realiza la conversión y `except ValueError` permite corregir entradas como `veinte` o `20.5`. |
| Favorito | `bool` | Se admite `S` o `N` en mayúsculas o minúsculas. Tras aplicar `upper()`, la comparación `respuesta == "S"` produce `True` o `False`. La ficha muestra Sí o No. |

En Python, un carácter se representa con un `str` de longitud 1. La respuesta S/N es temporal, igual que el porcentaje de tipo `float` que se calcula en el reporte. Ambos sirven para procesar los datos de los seis campos.

Si una entrada es inválida, se vuelve a pedir ese dato. Los contactos ya guardados y los campos válidos del registro en curso se conservan.

## Organización de la información

### Registro y encapsulamiento

`Contacto` reúne datos de distintos tipos que pertenecen a una misma persona. El prefijo doble `__` hace que Python cambie internamente el nombre del atributo y ayuda a evitar modificaciones accidentales. Las propiedades `@property` permiten leer, por ejemplo, `contacto.edad` sin exponer un método para cambiarla.

`AgendaTelefonica` administra su propio vector `__contactos` y el contador `__cantidad`. El menú crea una sola agenda y llama a sus métodos durante toda la sesión.

### Vector unidimensional

`np.empty(CAPACIDAD_MAXIMA, dtype=object)` reserva 100 posiciones para referencias a objetos `Contacto`. La constante `CAPACIDAD_MAXIMA` permite ajustar el límite en `main.py`.

Con tres contactos, los índices ocupados son 0, 1 y 2. El contador vale 3 e indica dónde guardar el siguiente. Antes de pedir datos, la agenda comprueba que quede espacio. El contador aumenta después de guardar el objeto.

La visualización y la búsqueda recorren `range(self.__cantidad)`. La búsqueda convierte el criterio y cada nombre a minúsculas con `lower()`. El operador `in` detecta coincidencias parciales y el ciclo continúa hasta el último registro.

### Matriz de resumen

Cada llamada a `generar_matriz()` crea una matriz de enteros con `np.zeros((3, 2), dtype=int)`. Cada contacto incrementa una sola celda según su categoría y su valor booleano.

| Fila | Categoría | Columna 0, favoritos | Columna 1, no favoritos |
| --- | --- | --- | --- |
| 0 | Familia | `matriz[0, 0]` | `matriz[0, 1]` |
| 1 | Trabajo | `matriz[1, 0]` | `matriz[1, 1]` |
| 2 | Otro | `matriz[2, 0]` | `matriz[2, 1]` |

Por ejemplo, un contacto de Trabajo que responde N aumenta `matriz[1, 1]`. Al sumar las seis celdas se obtiene la cantidad de contactos registrados. Las sumas de filas y columnas se calculan al imprimir el reporte, de modo que la matriz conserva sus dimensiones de 3 × 2.

Con contactos registrados, el porcentaje se calcula mediante `favoritos * 100.0 / total`. Si el total es cero, se conserva `0.0` para evitar la división entre cero. El formato `.2f` muestra dos decimales. Al pedir el reporte otra vez, la matriz empieza en cero y los valores coinciden mientras la agenda siga igual.

## Ventajas y limitaciones

| Estructura | Ventaja | Limitación |
| --- | --- | --- |
| Registro `Contacto` | Mantiene los seis campos de una persona juntos y permite leerlos por nombre. | Cambiar los campos exige ajustar la clase y las funciones que los usan. |
| Vector de objetos | Permite acceder por índice e insertar en la siguiente posición libre con el contador. | Reserva una capacidad fija. Buscar por nombre requiere recorrer los contactos. |
| Matriz entera | Resume las seis combinaciones en un espacio pequeño y facilita la verificación de los totales. | Las filas dependen de las tres categorías definidas. Cada reporte vuelve a recorrer el vector. |

Los datos existen únicamente en memoria. Al salir se pierden los contactos. El teléfono admite dígitos sin separadores y carece de una longitud fija. La validación del correo revisa el formato básico y no comprueba si existe la cuenta. La búsqueda distingue las tildes.

## Comprobación rápida con datos ficticios

Antes del primer registro, las opciones 2 y 4 permiten comprobar el aviso de agenda vacía y el porcentaje de `0.00%`. Después, usa la opción 1 para ingresar cada fila.

| Nombres | Teléfono | Correo | Categoría | Edad | Favorito |
| --- | --- | --- | --- | --- | --- |
| Ana Solís | `0990000001` | `ana@example.com` | 1 | 28 | s |
| Luis Vera | `020000002` | `luis.vera@example.org` | 2 | 31 | n |
| Ana Luz | `0003004` | `ana.luz+prueba@example.net` | 3 | 20 | S |

1. Durante el registro prueba un correo sin arroba o una edad negativa. Corrige el campo cuando se solicite.
2. Visualiza las tres fichas con la opción 2 y comprueba los ceros iniciales de los teléfonos.
3. En la opción 3, busca `aNa` para ver dos coincidencias y después `ZZZ` para comprobar el aviso de búsqueda sin resultados.
4. Solicita dos veces la opción 4. En ambos reportes deben aparecer dos favoritos de tres contactos, equivalentes al `66.67%`.
5. Sal con la opción 5. Al ejecutar el programa de nuevo, la agenda empieza vacía.

### Prueba del límite de 100 contactos

Con el entorno activo y el programa cerrado, pega este bloque en la terminal Bash de Ubuntu. Abre una sesión independiente, introduce 100 registros ficticios de Familia, intenta un registro adicional, solicita el reporte y sale. El comando `tail` deja visibles las últimas 30 líneas.

```bash
{
  for i in {1..100}
  do
    printf '1\nPersona %d\n09%08d\npersona%d@example.com\n1\n25\nS\n' "$i" "$i" "$i"
  done
  printf '1\n4\n5\n'
} | python main.py | tail -n 30
```

Comprueba que aparezca el aviso de agenda llena y que el reporte conserve 100 contactos y 100 favoritos. Esta prueba no modifica los archivos del proyecto.
