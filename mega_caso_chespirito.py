import sqlite3
import os

# ========================================================
# FUNCIÓN PARA CREAR LA BASE DE DATOS
# ========================================================

def crear_base():
    if os.path.exists("mega_chespirito.db"):
        return  # Ya existe, no la volvemos a crear

    conn = sqlite3.connect("mega_chespirito.db")
    cursor = conn.cursor()

    # TABLAS
    cursor.execute("""
        CREATE TABLE Personajes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            universo TEXT
        );
    """)

    cursor.execute("""
        CREATE TABLE Lugares (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT
        );
    """)

    cursor.execute("""
        CREATE TABLE Pistas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descripcion TEXT,
            personaje_id INTEGER,
            lugar_id INTEGER,
            es_verdadera INTEGER,
            FOREIGN KEY (personaje_id) REFERENCES Personajes(id),
            FOREIGN KEY (lugar_id) REFERENCES Lugares(id)
        );
    """)

    cursor.execute("""
        CREATE TABLE Culpables (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            personaje_id INTEGER,
            FOREIGN KEY (personaje_id) REFERENCES Personajes(id)
        );
    """)

    # PERSONAJES
    personajes = [
        ("El Chavo", "Chavo del 8"),
        ("Don Ramón", "Chavo del 8"),
        ("La Chilindrina", "Chavo del 8"),
        ("Quico", "Chavo del 8"),
        ("Doña Florinda", "Chavo del 8"),
        ("Profesor Jirafales", "Chavo del 8"),
        ("El Señor Barriga", "Chavo del 8"),
        ("Ñoño", "Chavo del 8"),
        ("La Popis", "Chavo del 8"),
        ("Chapulín Colorado", "Chapulín Colorado"),
        ("Doctor Chapatín", "Doctor Chapatín"),
        ("El Chómpiras", "Los Caquitos"),
        ("El Botija", "Los Caquitos"),
        ("Doña Nachita", "Los Caquitos"),
        ("Chaparrón Bonaparte", "Los Chifladitos"),
        ("Lucas Tañeda", "Los Chifladitos")
    ]

    cursor.executemany("INSERT INTO Personajes (nombre, universo) VALUES (?,?)", personajes)

    # LUGARES
    lugares = [
        ("La Vecindad",),
        ("Patio Central",),
        ("Casa de Don Ramón",),
        ("Casa de Doña Florinda",),
        ("Barril del Chavo",),
        ("Cuartel del Chapulín",),
        ("Consultorio del Doctor Chapatín",),
        ("Guarida de los Caquitos",),
        ("Banca de los Chifladitos",),
        ("Supermercado de Don Barriga",)
    ]

    cursor.executemany("INSERT INTO Lugares (nombre) VALUES (?)", lugares)

    # PISTAS
    pistas = [
        # --- Pistas verdaderas para Quico ---
        ("Quico tenía migas en la camisa después del robo.", 4, 1, 1),
        ("Se escuchó un '¡mami! ¡mami!' antes de que desapareciera la torta.", 4, 2, 1),
        ("La Chilindrina vio a un niño corriendo hacia la casa de Doña Florinda.", 4, 4, 1),

        # --- Pistas verdaderas para El Chómpiras ---
        ("Se encontró un guante negro cerca del patio.", 12, 2, 1),
        ("El Botija dijo que el Chómpiras llegó con comida 'prestada'.", 12, 8, 1),
        ("Lo vieron preguntando por tortas en el supermercado.", 12, 10, 1),

        # --- Pistas falsas ---
        ("El Chapulín estaba persiguiendo al Rascabuches, no robando tortas.", 10, 6, 0),
        ("Don Barriga solo estaba cobrando la renta ese día.", 7, 1, 0),
        ("Doctor Chapatín llevaba su bolsita vieja, no una torta.", 11, 7, 0),
        ("Chaparrón Bonaparte dijo: 'No me ha de creer que yo no fui'.", 15, 9, 0),
        ("Lucas Tañeda estaba contando chistes cerca del barril.", 16, 5, 0)
    ]

    cursor.executemany("""
        INSERT INTO Pistas (descripcion, personaje_id, lugar_id, es_verdadera)
        VALUES (?,?,?,?)
    """, pistas)

    # CULPABLES
    cursor.executemany("INSERT INTO Culpables (personaje_id) VALUES (?)", [
        (4,),   # Quico
        (12,)   # El Chómpiras
    ])

    conn.commit()
    conn.close()


# ========================================================
# MENÚ
# ========================================================

def menu():
    print("\n===============================")
    print(" CASO: ROBO DE LA TORTA DEL CHAVO")
    print("===============================\n")
    print("Escribe una consulta SQL para investigar.")
    print("Ejemplos:")
    print("  SELECT * FROM Personajes;")
    print("  SELECT * FROM Pistas WHERE es_verdadera = 1;")
    print("  SELECT * FROM Lugares;")
    print("  SELECT descripcion FROM Pistas WHERE personaje_id = 4;")
    print("  SELECT * FROM Culpables;  <-- Para resolver el caso")
    print("\nPara salir escribe: salir\n")


# ========================================================
# VERIFICAR FINAL (CORREGIDO)
# ========================================================

def verificar_final(query, filas):
    # Solo terminar si la consulta incluye la tabla Culpables
    texto = query.lower().replace(" ", "")
    if "fromculpables" not in texto:
        return False

    culpables_correctos = {"Quico", "El Chómpiras"}
    encontrados = set()

    for fila in filas:
        for col in fila:
            if isinstance(col, str) and col in culpables_correctos:
                encontrados.add(col)

    if encontrados == culpables_correctos:
        print("\n============================================")
        print(" ¡CASO RESUELTO!")
        print(" Los culpables del robo fueron:")
        print("  ✔ Quico")
        print("  ✔ El Chómpiras")
        print("============================================\n")
        return True

    return False


# ========================================================
# FUNCIÓN PRINCIPAL
# ========================================================

def jugar():
    crear_base()
    conn = sqlite3.connect("mega_chespirito.db")
    cursor = conn.cursor()

    print("\n============================================")
    print("  BIENVENIDO AL MEGA CASO DE CHESPIRITO")
    print("============================================")
    print("Tu misión: resolver quién robó la torta del Chavo.")
    print("Usa consultas SQL para investigar.")
    print("============================================\n")

    while True:
        menu()
        query = input("SQL> ")

        if query.lower() == "salir":
            print("Saliendo del juego...")
            break

        try:
            cursor.execute(query)
            filas = cursor.fetchall()

            for fila in filas:
                print(fila)

            if verificar_final(query, filas):
                break

        except Exception as e:
            print("Error en la consulta:", e)

    conn.close()


# ========================================================
# EJECUCIÓN
# ========================================================

if __name__ == "__main__":
    jugar()