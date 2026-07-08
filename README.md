# ae-suplementaria-bim2-oct26-feb27
# ae-suplementaria-bim2-aa2025

# Sistema de Reserva de Canchas Deportivas

## Problemática

Un complejo deportivo ofrece diferentes canchas para la práctica de actividades recreativas, como **Fútbol**, **Baloncesto**, **Vóley** y **Tenis**. Actualmente, las reservas se registran de forma manual, lo que ocasiona conflictos por la asignación de horarios, errores en la disponibilidad y dificultades para consultar las reservas realizadas.

Para mejorar este proceso, se requiere desarrollar un programa en Python que permita administrar las reservas de las canchas, controlando la disponibilidad de horarios y almacenando todas las reservas efectuadas.

---

## Requerimientos

El programa debe permitir:

- Registrar el nombre y apellido de la persona que desea realizar una reserva.
- Mostrar el listado de canchas disponibles y la cantidad de horarios libres para cada una.
- Permitir que el usuario seleccione una cancha para realizar la reserva.
- Validar la disponibilidad de horarios antes de confirmar la reserva.
- Si existe disponibilidad, registrar la reserva y actualizar la cantidad de horarios disponibles.
- Si no existe disponibilidad, informar al usuario que no es posible realizar la reserva.
- Almacenar todas las reservas realizadas para su posterior consulta.
- Mostrar el listado completo de reservas registradas.
- Utilizar obligatoriamente las estructuras de datos definidas en los apartados siguientes.
- Comentar, con sus propias palabras, la razón de uso y funcionamiento de la función `obtener_nombre`.
- Incluir un menú que permita acceder a las diferentes opciones del sistema.

---

## Menú del sistema

El programa debe incluir el siguiente menú:

1. Reservar una cancha.
2. Ver reservas realizadas.
3. Salir del sistema.

---

## Consideraciones

Para desarrollar la solución se debe:

- Utilizar funciones para organizar el programa.
- Mantener el menú en ejecución hasta que el usuario decida salir.
- Emplear obligatoriamente las estructuras de datos proporcionadas.

---

## Estructuras obligatorias

En el archivo donde se desarrollará la solución se deben utilizar las siguientes estructuras:

```python
# Lista de canchas disponibles
canchas = ["Fútbol", "Baloncesto", "Vóley", "Tenis"]

# Horarios disponibles por cancha
horarios_disponibles = [10, 8, 6, 5]

# Relación entre canchas y horarios:
# - Fútbol tiene 10 horarios disponibles
# - Baloncesto tiene 8 horarios disponibles
# - Vóley tiene 6 horarios disponibles
# - Tenis tiene 5 horarios disponibles

# Lista para almacenar las reservas
reservas = []
```

---

## Función obligatoria

El programa debe incluir obligatoriamente la siguiente función:

```python
def obtener_nombre():
    nombre = input("Ingrese nombre: ").strip()
    if nombre:
        return nombre
    else:
        print("El nombre no puede estar vacío.")
        return obtener_nombre()
```

---

## Comentario obligatorio

El estudiante debe comentar, con sus propias palabras, la razón de uso y funcionamiento de la función `obtener_nombre`.

---

## Flujo de datos esperado

1. El usuario selecciona la opción **Reservar una cancha**.
2. El sistema solicita el nombre del usuario utilizando la función `obtener_nombre`.
3. El sistema solicita el apellido del usuario.
4. Se muestran las canchas disponibles junto con la cantidad de horarios libres.
5. El usuario selecciona la cancha que desea reservar.
6. El sistema verifica si existen horarios disponibles.
7. Si existen horarios:
   - Se registra la reserva.
   - Se descuenta un horario disponible de la cancha seleccionada.
   - Se muestra un mensaje de confirmación.
8. Si no existen horarios disponibles:
   - Se informa al usuario que no es posible realizar la reserva.
9. La reserva se almacena en la lista `reservas`, utilizando un diccionario o una lista interna.
10. El usuario puede consultar todas las reservas registradas.
11. El programa continúa ejecutándose hasta que el usuario seleccione la opción **Salir del sistema**.
