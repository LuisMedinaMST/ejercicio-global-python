class Ship:
    def __init__(self, name, size):
        self.name = name
        self.size = size
        self.positions = []
        self.hits = 0

    def place_ship(self, start_row, start_col, direction, board):

        positions = [] 

        for i in range(self.size):
            if direction == 'H':
                row = start_row
                col = start_col + i
            else: 
                row = start_row + i
                col = start_col

            if not (0 <= row < 10 and 0 <= col < 10):
                return False 

            if board[row][col] != ' ':
                return False 

            positions.append((row, col))

        for row, col in positions:
            board[row][col] = self.name[0] 
            self.positions.append((row, col)) 
        
        return True


    def hit(self):
        self.hits += 1
        if self.hits == self.size:
            print("Barco hundido.")
            return True
        else:
            return False

class Destroyer(Ship):
    def __init__(self):
        super().__init__("Destructor", 2)

class Submarine(Ship):
    def __init__(self):
        super().__init__("Submarino", 3)

class Battleship(Ship):
    def __init__(self):
        super().__init__("Acorazado", 4)


class Player:
    def __init__(self, name):
        self.name = name
        self.board = []
        self.ships = []
        self.hits = []

        for f in range(10):
            fila_board = []
            fila_hits = []

            for c in range(10):
                fila_board.append(" ")
                fila_hits.append(" ")

            self.board.append(fila_board)
            self.hits.append(fila_hits)
    
    def place_ships(self):
        ships_to_place = [Destroyer(), Submarine(), Battleship()]
        for ship in ships_to_place:
            print(f"Coloquemos el barco {ship.name}")

            self.print_board()

            while True:
                try:
                    row = int(input("Elige la posición en fila para tu barco, entre 0 y 9: "))
                    column = int(input("Elige la posición en columna para tu barco, entre 0 y 9: "))
                    direction = input("Elige si su posicion será horizontal (con H) o vertical (con V): ").upper()

                    success = ship.place_ship(row, column, direction, self.board)
                    if success == True:
                        print(f"{ship.name} colocado exitosamente")
                        self.ships.append(ship)
                        self.print_board()
                        break
                    else:
                        print("El barco no cabe en esa posición. Vuelve a intentarlo.")
                except ValueError:
                    print("Debes escribir un número.")

    def print_board(self):
        print("--- TABLERO ---")
        
        separador = "-" * 31

        for fila in self.board:
            print(separador)    
            texto_fila = "|" 
            
            for casilla in fila:
                texto_fila += casilla + " |" 
            
            print(texto_fila)
        print(separador)

    def attack(self, opponent):
        try:
            target_row_slot = int(input("Elige la posición en fila a la que dispararás, entre 0 y 9: "))
            target_col_slot = int(input("Elige la posición en columna a la que dispararás, entre 0 al 9: "))

            if not (0 <= target_row_slot < 10 and 0 <= target_col_slot < 10):
                print("Tu posición de fila o de columna, o ambas, rebasa(n) las posiciones existentes. Escribe un número entre 0 y 9.")
                return False
            if self.hits[target_row_slot][target_col_slot] != " ":
                print("Ya atacaste aquí")
                return False
            else:
                if opponent.board[target_row_slot][target_col_slot] != " ":
                    print("¡Tocado!")

                    self.hits[target_row_slot][target_col_slot] = "X"
                    opponent.board[target_row_slot][target_col_slot] = "X"
      
                    for ship in opponent.ships:
                        if (target_row_slot, target_col_slot) in ship.positions:
                            if ship.hit():
                                print(f"¡Hundiste mi {ship.name}!")
                                break # Ya lo encontramos, no hace falta seguir buscando            
                else:
                    print("¡Agua!")
                    self.hits[target_row_slot][target_col_slot] = "A"
                    opponent.board[target_row_slot][target_col_slot] = "A"
            
            return True
                           
        except ValueError:
            print("Debes escribir un número entre 0 y 9.")
            return False
        
    def all_ships_sunk(self):
        for ship in self.ships:
            if ship.hits < ship.size:
                return False
        print("Se hundieron todos tus barcos.")
        return True
    
class BattleShipGame:
    def __init__(self, player1, player2):
        self.player1 = player1
        self.player2 = player2

    def play(self):
        print("Les damos la bienvenida a este juego de batalla naval")

        print(f"{self.player1.name}, es tu turno de colocar tus barcos.")
        self.player1.place_ships()

        print(f"{self.player2.name}, es tu turno de colocar tus barcos.")
        self.player2.place_ships()

        while True:
            print(f"Turno de {self.player1.name} para atacar a {self.player2.name}:")
            while not self.player1.attack(self.player2):
                pass
            if self.player2.all_ships_sunk():
                print("Ganó el jugador 1.")
                break

            print(f"Turno de {self.player2.name} para atacar a {self.player1.name}:")
            while not self.player2.attack(self.player1):
                pass
            if self.player1.all_ships_sunk():
                print("Ganó el jugador 2.")
                break

# --- EJECUCIÓN DEL JUEGO ---

# 1. Crear los jugadores
nombre1 = input("Introduce el nombre del Jugador 1: ")
nombre2 = input("Introduce el nombre del Jugador 2: ")

jugador1 = Player(nombre1)
jugador2 = Player(nombre2)

# 2. Iniciar el juego
# Pasamos los jugadores al constructor de la clase juego
juego = BattleShipGame(jugador1, jugador2)

# 3. ¡A jugar!
juego.play()

        




  
