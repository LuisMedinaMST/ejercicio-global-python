class Asiento:
    def __init__(self, fila, columna):
        self.fila = fila
        self.columna = columna
        self.ocupado = False #asiento libre

    def reservar(self):
        if not self.ocupado:#if the seat is free
            self.ocupado = True
            return True
        else:
            return False

    def __str__(self):
        if self.ocupado:
            return "[X]"
        else:
            return "[O]"
        
class Cine:
    def __init__(self, fila, columna):
        self.fila = fila
        self.columna = columna
        self.sala = []

        for f in range(fila):
            fila_actual = []

            for c in range(columna):
                asiento = Asiento(f, c)
                fila_actual.append(asiento)

            self.sala.append(fila_actual)

    def mostrar_sala(self):
        for f in self.sala:
            texto_fila = " "
            for a in f:
                texto_fila += str(a) + " "

            print(texto_fila)

    def reservar_asiento(self, fila, columna):
        asiento_seleccionado = self.sala[fila][columna]

        if asiento_seleccionado.reservar():
            print(f"Reservación exitosa del asiento {asiento_seleccionado.fila} {asiento_seleccionado.columna}")
        
        else:
            print("Este asiento ya está ocupado.")       

mi_cine = Cine(5,5)

print("Te damos la bienvenida al sistema de reserva de asientos de la sala de cine.")
print("A continuación te presentamos los asientos disponibles [O] u ocupados [X] de la sala de cine.")
mi_cine.mostrar_sala()

while True:
    try:

        fila_elegida = int(input("Para elegir la fila del asiento que quieres reservar, escribe un número de 0 al 4, donde el 0 es la primera fila a la izquierda y el 4 es la última fila a la derecha (o escribe -1 para salir): "))
    
        if fila_elegida == -1:
            print("Elegiste salir del sistema de reservaciones. ¡Hasta luego!")
            break

        columna_elegida = int(input("Ingresa la columna del asiento que deseas reservar. Escribe un número de 0 al 4. El 0 es la primera columna a la izquierda y el 4 es la última columna a la derecha: "))

        if fila_elegida in range(5) and columna_elegida in range(5):
            mi_cine.reservar_asiento(fila_elegida, columna_elegida)

            mi_cine.mostrar_sala()
        
            respuesta_usuario = input("¿Deseas reservar otro asiento? (S/N): ")
            if respuesta_usuario.lower() == "n":
                print("Gracias por usar el sistema de reservación. ¡Hasta luego!")
                break
        else:
            print("¡Error! Debes ingresar números entre 0 y 4. Intenta de nuevo.")

    except ValueError:
        print("¡Oye! Eso no es un número. Intenta de nuevo.")



    


  
