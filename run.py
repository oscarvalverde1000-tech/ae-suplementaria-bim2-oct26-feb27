# Sistema de reservas de canchas deportivas 
# Numero de canchas disponibles
canchas = ["Futbol", "baloncesto", "Voley", "Tenis"]
# Horarios disponibles por cancha 
horarios_disponibles = [10, 8, 6, 5]
# Listas para almacenar reservas 
reservas = []
# Esta funcion solicita el nombre del usuario y verifica 
# que no este vacio. Si no ingresa, la funcion se llama nuevamente hasta obtener dato valido.

def obtener_nombre():
  nombre = input("Ingrese nombre: ").strip()
  if nombre:
    return nombre
  else: 
    print( "El nombre no puede estar vacio.")
    return obtener_nombre()


# Funcion para mostrar las cnachas y sus horarios libres
def mostrar_canchas():
  print("\n--- CANCHAS DISPONIBLES ---")
  for i in range(len(canchas)):
    print(f"{i+1}. {canchas[i]} - Horarios libres: {horarios_disponibles[i]}")

# Funcion para registrar una reserva 
def reservar_cancha():
  nombre = obtener_nombre()
  apellido= input("ingrese apellido: "). strip()
  
  while not apellido: 
    print("El apellido no puede estar vacio.")
    apellido = input("ingrese apellido: ").srtip()
    
  mostrar_canchas()
  opcion = input("selecciona una cancha: ")
  
  if opcion not in ["1", "2", "3", "4"]:
      print("opcion no valida.")
      return
    
    indice = int(opcion) - 1

    if horarios_disponibles[indice] > 0:
      reserva = {
        "nombre": nombre,
        "apellido": apellido,
        "cancha": canchas[indice]
      }
      reservas.append(reserva)
      horarios_disponibles[indice] -= 1
      print("Reserva realizada correctamente.")
    else:
      print("No existe horarios disponibles.")
      
reservar_cancha()    
















  
    
      
