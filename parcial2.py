inventario = {
  "1": {"titulo": "Michael Jackson", "precio": 15000, "boletas": 5},
    "2": {"titulo": "Karate Kid", "precio": 12000, "boletas": 34},
    "3": {"titulo": "Jason", "precio": 18000, "boletas": 45},
}
def mostrar_bienvenida():
    print("==Bienvenido al poke-cine==")

def mostrar_cartelera():
    print("\n lo que hay disponible:")
    for id_peli, info in inventario.items():
        print(f"{id_peli}. {info['titulo']} - ${info['precio']} (Disponibles: {info['boletas']})")

def procesar_compra():
    while True:
        mostrar_cartelera()
        try:
            opcion = input("\nSeleccione el número de la película (o 's' para salir): ").lower()
            if opcion == 's':
                break
            if opcion not in inventario:
                raise KeyError("Esa opcion no esta en cartelera")
            cantidad = int(input(f"¿cuantas personas van a ver {inventario[opcion]['titulo']}?: "))
            if cantidad <= 0:
                raise KeyError("La cantidad de personas debe de ser mayor a 0")
            peli = inventario[opcion]
            if cantidad > peli["boletas"]:
                print(f"\nError Solo nos quedan {peli['boletas']} boletas.")
                continue
            total = cantidad * peli["precio"]
            peli["boletas"] -= cantidad 
            print("\nRecibo de compra")
            print(f"Película: {peli['titulo']}")
            print(f"Personas: {cantidad}")
            print(f"Total a pagar: ${total}")
            print("Gracias por su compra")
        except ValueError:
            print("Porfavor ingrese un numero valido")
        except KeyError as e:
            print(f"Error: {e}")         
            
mostrar_bienvenida()
procesar_compra()
