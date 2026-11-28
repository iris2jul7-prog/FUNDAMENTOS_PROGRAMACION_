# CITA PLUS - Sistema de registro de citas
# Alumna: Iris Garcia Reséndiz
# Matrícula: 7311203
# Materia: Fundamentos de programación
# Negocio: Fisioterapeuta Lupita
# Problema: Registro manual y duplicación de citas.
# Solución: automatizar las citas y almacenar los datos en archivos TXT.

import time  
import csv
from pathlib import Path
from datetime import date, timedelta

CARPETA = Path(__file__).resolve().parent

# - Datos fijos del negocio -
DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
SERVICIOS = [
    ["Fisioterapia general", 400],
    ["Rehabilitación deportiva", 400],
    ["Terapia de sanación", 400],
    ["Electroterapia", 300],
]
HORA_INICIO = 11
HORA_FIN = 21

# Archivos permanentes del consultorio
ARCHIVOS = {
    "citas.txt": ["Fecha registro", "Paciente", "Telefono", "Edad", "Servicio", "Dia", "Hora", "Usuario", "Fecha cita", "Primera vez"],
    "horarios.txt": ["Fecha registro", "Fecha cita", "Dia", "Hora inicio", "Hora fin"],
    "pacientes.txt": ["Fecha registro", "Paciente", "Telefono", "Edad", "Primera vez"],
    "servicios.txt": ["Fecha registro", "Servicio", "Precio"]
}


def inicializar_archivos(Fecha):
    """Crea los cuatro TXT sin borrar los que ya existen."""
    for nombre, encabezado in ARCHIVOS.items():
        try:
            with open(CARPETA / nombre, "x", encoding="utf-8", newline="") as archivo:
                escritor = csv.writer(archivo, delimiter="|")
                escritor.writerow(encabezado)
                if nombre == "servicios.txt":
                    for servicio, precio in SERVICIOS:
                        escritor.writerow([fecha_texto(Fecha), servicio, precio])
                else:
                    escritor.writerow(["Creado: " + fecha_texto(Fecha)])
        except FileExistsError:
            pass
        except OSError as error:
            print("No se pudo crear", nombre, ":", error)


def anexar_registro(nombre, datos):
    """Agrega un renglón sin borrar los anteriores."""
    try:
        ruta = CARPETA / nombre
        if not ruta.is_file():
            raise FileNotFoundError(nombre)
        with open(ruta, "a", encoding="utf-8", newline="") as archivo:
            csv.writer(archivo, delimiter="|").writerow(datos)
        return True
    except OSError as error:
        print("No se pudo guardar", nombre, ":", error)
        return False


def leer_registros(nombre):
    """Lee los registros de un TXT y omite su encabezado y fecha de creación."""
    try:
        with open(CARPETA / nombre, "r", encoding="utf-8", newline="") as archivo:
            lector = csv.reader(archivo, delimiter="|")
            if next(lector, None) != ARCHIVOS[nombre]:
                print("Formato incompatible en", nombre)
                return None
            return [fila for fila in lector if len(fila) == len(ARCHIVOS[nombre])]
    except (OSError, UnicodeError, csv.Error) as error:
        print("No se pudo leer", nombre, ":", error)
        return None


# -- Menú --
# Cada renglón es [número de opción, texto que se muestra]
MENU = [
    ["1", "Registrar una cita"],
    ["2", "Ver citas agendadas"],
    ["3", "Ver catálogo de servicios"],
    ["4", "Administración de archivos"],
    ["5", "Salir"],
]

#muestra que se esta cargando el sistema
def pantalla_carga():
    """Muestra una barra de carga que avanza en la consola.
    Son 11 pasos de 0.3 s = 3.3 segundos (menos de 5 s)."""
    print()
    for paso in range(11):
        barra = "#" * paso + "-" * (10 - paso)
        # end="\r" regresa el cursor al inicio del renglón,
        # así la barra se "mueve" en el mismo lugar.
        print("Cargando Cita Plus [" + barra + "] " + str(paso * 10) + "%", end="\r")
        time.sleep(0.3)
    print()
    print("¡Listo!")
    print()

#Pide el nombre de quien registra datos
def pedir_nombre():
    """Pide el nombre o nickname del usuario. No acepta vacío."""
    nombre = input("Escribe tu nombre o nickname: ").strip()
    while nombre == "":
        print("El nombre no puede estar vacío.")
        nombre = input("Escribe tu nombre o nickname: ").strip()
    return nombre


def bienvenida(nombre):
    """Arma y muestra la bienvenida formal usando operaciones de strings."""
    nombre_bonito = nombre.title()
    linea = "=" * (30 + len(nombre_bonito))
    print(linea)
    print(f"  Bienvenida/o, {nombre_bonito}, a CITA PLUS")
    print("  Consultorio " + "Fisioterapeuta Lupita".upper())
    print(linea)


def pedir_fecha():
    """Pide la fecha de operación dd/mm/aaaa y la regresa como tupla.
    Si el formato o los números están mal, la vuelve a pedir."""
    while True:
        texto = input("Fecha de operación (dd/mm/aaaa): ").strip()
        try:
            partes = texto.split("/")
            if len(partes) != 3:
                #Error a propósito para caer en el except
                raise ValueError("faltan partes")
            dia = int(partes[0])
            mes = int(partes[1])
            anio = int(partes[2])
            if mes < 1 or mes > 12 or dia < 1 or dia > 31 or anio < 2000:
                raise ValueError("fuera de rango")
            date(anio, mes, dia)       # Comprueba que la fecha exista
            Fecha = dia, mes, anio      # La fecha se guarda en una TUPLA
            return Fecha
        except ValueError:
            print("Fecha no válida. Ejemplo correcto: 25/11/2026")


def fecha_texto(Fecha):
    """Convierte la tupla (dia, mes, anio) en texto dd/mm/aaaa."""
    dia, mes, anio = Fecha
    return f"{dia:02d}/{mes:02d}/{anio}"


def mostrar_menu():
    """Dibuja el menú recorriendo la matriz MENU con un for."""
    print()
    print("---------- MENÚ PRINCIPAL ----------")
    for renglon in MENU:
        print(" " + renglon[0] + ". " + renglon[1])
    print("------------------------------------")

#Asegura que el numero sea numero entero
def pedir_entero(mensaje, minimo, maximo):
    """Pide un número entero entre minimo y maximo.
    Si escriben letras o un número fuera de rango, lo vuelve a pedir."""
    while True:
        try:
            numero = int(input(mensaje))
            if numero >= minimo and numero <= maximo:
                return numero
            print("Debe ser un número entre", minimo, "y", maximo, ".")
        except ValueError:
            print("Eso no es un número. Intenta otra vez.")

#consulta para no juntar horas
def horario_ocupado(fecha_cita, hora):
    """Consulta las citas guardadas para evitar duplicar un horario."""
    registros = leer_registros("citas.txt")
    if registros is None:
        return None
    return any(cita[8] == fecha_cita and cita[6] == str(hora) for cita in registros)

#registra citas 
def registrar_cita(Fecha, usuario):
    """Opción 1: registra una cita respetando las reglas del negocio.
    usuario es el nombre de quien está usando el programa y hace la reservación."""
    # Nombre del paciente
    paciente = input("Nombre del paciente: ").strip().title()
    while paciente == "":
        print("El nombre no puede estar vacío.")
        paciente = input("Nombre del paciente: ").strip().title()

    # Teléfono: 10 dígitos y solo números
    telefono = input("Teléfono (10 dígitos): ").strip()
    while len(telefono) != 10 or not telefono.isdigit():
        print("El teléfono debe tener 10 dígitos, solo números.")
        telefono = input("Teléfono (10 dígitos): ").strip()

    edad = pedir_entero("Edad: ", 1, 110)

    # Servicio: se muestra recorriendo la lista SERVICIOS
    for i in range(len(SERVICIOS)):
        print(" ", i + 1, ")", SERVICIOS[i][0], "- $", SERVICIOS[i][1])
    servicio = SERVICIOS[pedir_entero("Servicio (1-4): ", 1, 4) - 1][0]

    # Día y hora; si ya está ocupado se vuelve a pedir
    while True:
        for i in range(len(DIAS)):
            print(" ", i + 1, ")", DIAS[i])
        dia = DIAS[pedir_entero("Día de la cita (1-5): ", 1, 5) - 1]
        hora = pedir_entero("Hora de inicio (11 a 21): ", HORA_INICIO, HORA_FIN)
        # Se conserva la elección del día y se calcula su próxima fecha.
        d, m, a = Fecha
        operacion = date(a, m, d)
        diferencia = (DIAS.index(dia) - operacion.weekday()) % 7
        fecha_cita = (operacion + timedelta(days=diferencia)).strftime("%d/%m/%Y")
        print("Fecha de la cita:", fecha_cita)
        ocupado = horario_ocupado(fecha_cita, hora)
        if ocupado is None:
            return
        if ocupado:
            print("Lo siento, el " + dia + " a las " + str(hora) + ":00 ya está ocupado.")
            print("Elige otro día u hora.")
        else:
            break

    respuesta = input("¿Es paciente de primera vez? (si/no): ").strip().lower()
    while respuesta != "si" and respuesta != "no":
        respuesta = input("Escribe si o no: ").strip().lower()

    # Se guarda la cita con la fecha de operación y quién la registró
    registro = fecha_texto(Fecha)
    if not anexar_registro("citas.txt", [registro, paciente, telefono, edad, servicio, dia, hora, usuario.title(), fecha_cita, respuesta]):
        return
    if not anexar_registro("horarios.txt", [registro, fecha_cita, dia, f"{hora}:00", f"{hora + 1}:00"]):
        print("La cita se guardó, pero no se actualizó horarios.txt.")
    if not anexar_registro("pacientes.txt", [registro, paciente, telefono, edad, respuesta]):
        print("La cita se guardó, pero no se actualizó pacientes.txt.")

    print()
    print("--- Cita registrada ---")
    print("Paciente:", paciente)
    print("Servicio:", servicio)
    print("Día:", dia, fecha_cita)
    print("Horario:", str(hora) + ":00 a " + str(hora + 1) + ":00")
    print("Registrada por:", usuario.title())
    if respuesta == "si":
        print("Nota: por ser primera vez, llegar 15 minutos antes.")
    if edad >= 60:
        print("Nota: paciente adulto mayor.")


def ver_citas():
    """Opción 2: muestra todas las citas registradas."""
    citas = leer_registros("citas.txt")
    if citas is None:
        return
    if len(citas) == 0:
        print("Todavía no hay citas registradas.")
        return
    print("--- Citas agendadas ---")
    numero = 1
    for cita in citas:
        print(str(numero) + ". Fecha de registro: " + cita[0])
        print("   Paciente: " + cita[1])
        print("   Servicio: " + cita[4])
        try:
            hora_fin = int(cita[6]) + 1
        except ValueError:
            print("   Horario inválido en el archivo.")
            continue
        print("   Cita: " + cita[5] + " " + cita[8] + " de " + str(cita[6]) + ":00 a " + str(hora_fin) + ":00")
        print("   Registrada por: " + cita[7])
        numero = numero + 1

#muestra las opciones de servicios con las que cuenta el consultorio
def ver_catalogo():
    """Opción 3: muestra el catálogo de servicios."""
    print("--- Catálogo de servicios ---")
    registros = leer_registros("servicios.txt")
    if registros is None:
        return
    for i, fila in enumerate(registros, 1):
        print(" ", i, ")", fila[1], "- $", fila[2])
    print("Horario: lunes a viernes, citas de 11:00 a 22:00 (1 hora cada una).")

#Verifica que el usuario siga activo
def inactividad():
    """Simula 10 minutos sin actividad con un for (1 vuelta = 1 minuto).
    Regresa True si el usuario quiere seguir y False si quiere volver al inicio."""
    print("No elegiste ninguna opción...")
    for minuto in range(1, 11):
        print("  Minuto", minuto, "de inactividad")
        time.sleep(0.2)
    respuesta = input("¿Deseas continuar? (si/no): ").strip().lower()
    # Se vuelve a preguntar hasta que conteste si o no
    while respuesta != "si" and respuesta != "no":
        respuesta = input("Respuesta no válida. Escribe si o no: ").strip().lower()
    return respuesta == "si"

#Gestion de archivos
MENU_ARCHIVOS = [
    ["1", "Ver archivos disponibles"],
    ["2", "Consultar un archivo"],
    ["3", "Crear un archivo nuevo"],
    ["4", "Agregar un registro"],
    ["5", "Regresar al menú principal"]
]


def lista_archivos():
    """Muestra los TXT disponibles y devuelve un diccionario."""
    try:
        archivos = {i: ruta.name for i, ruta in enumerate(
            sorted(r for r in CARPETA.glob("*.txt") if r.is_file()), 1)}
        for numero, nombre in archivos.items():
            print(numero, "-", nombre)
        if not archivos:
            print("No hay archivos disponibles.")
        return archivos
    except OSError as error:
        print("Error al listar archivos:", error)
        return {}


def nombre_archivo(texto):
    """Valida un nombre de archivo local."""
    if not texto or any(c in texto for c in '/\\:*?"<>|') or texto in (".", ".."):
        print("Nombre de archivo no válido.")
        return None
    if not texto.lower().endswith(".txt"):
        texto += ".txt"
    return texto


def elegir_archivo():
    """Permite elegir un TXT por número o nombre."""
    archivos = lista_archivos()
    texto = input("Número o nombre del archivo: ").strip()
    if texto.isdigit():
        nombre = archivos.get(int(texto))
        if nombre is None:
            print("Número de archivo no válido.")
        return nombre
    return nombre_archivo(texto)


def consultar_archivo():
    """Muestra el contenido del archivo seleccionado."""
    nombre = elegir_archivo()
    if nombre is None:
        return
    try:
        with open(CARPETA / nombre, "r", encoding="utf-8") as archivo:
            print(archivo.read())
    except (OSError, UnicodeError) as error:
        print("No se pudo abrir el archivo:", error)


def crear_archivo(Fecha):
    """Crea un TXT adicional con la fecha de operación."""
    nombre = nombre_archivo(input("Nombre del nuevo archivo: ").strip())
    if nombre is None:
        return
    descripcion = input("Descripción: ").strip()
    try:
        with open(CARPETA / nombre, "x", encoding="utf-8") as archivo:
            archivo.write(f"Creado: {fecha_texto(Fecha)}\n{descripcion}\n")
        print("Archivo creado correctamente.")
    except OSError as error:
        print("No se pudo crear el archivo:", error)


def agregar_registro(Fecha):
    """Agrega registros a archivos adicionales sin borrar información."""
    nombre = elegir_archivo()
    if nombre is None:
        return
    if nombre.lower() in ARCHIVOS:
        print("Archivo protegido. Sus datos se guardan mediante el registro de citas o el catálogo.")
        return
    registro = input("Nuevo registro: ").strip()
    if not registro:
        print("El registro no puede estar vacío.")
        return
    if anexar_registro(nombre, [fecha_texto(Fecha), registro]):
        print("Registro agregado correctamente.")


def menu_archivos(Fecha):
    """Controla el submenú de archivos."""
    while True:
        print("\n------ ADMINISTRACIÓN DE ARCHIVOS ------")
        for renglon in MENU_ARCHIVOS:
            print(" " + renglon[0] + ". " + renglon[1])
        opcion = input("Elige una opción: ").strip()
        if opcion == "1":
            lista_archivos()
        elif opcion == "2":
            consultar_archivo()
        elif opcion == "3":
            crear_archivo(Fecha)
        elif opcion == "4":
            agregar_registro(Fecha)
        elif opcion == "5":
            return
        elif opcion == "":
            if not inactividad():
                return False
        else:
            print("Opción no válida.")


def main():
    """Controla todo el programa: inicio, menú y regreso al inicio."""
    salir = False
    while not salir:                      # Ciclo de la pantalla de inicio
        print()
        print("******** CITA PLUS - INICIO ********")
        nombre = pedir_nombre()
        bienvenida(nombre)
        pantalla_carga()
        Fecha = pedir_fecha()
        print("Fecha de operación:", fecha_texto(Fecha))
        inicializar_archivos(Fecha)

        volver_inicio = False
        while not volver_inicio and not salir:    # Ciclo del menú
            mostrar_menu()
            opcion = input("Elige una opción: ").strip()
            if opcion == "":
                # Enter vacío: inactividad. Si dice "no", vuelve al inicio.
                if not inactividad():
                    volver_inicio = True
            elif opcion == "1":
                registrar_cita(Fecha, nombre)
            elif opcion == "2":
                ver_citas()
            elif opcion == "3":
                ver_catalogo()
            elif opcion == "4":
                if menu_archivos(Fecha) is False:
                    volver_inicio = True
            elif opcion == "5":
                print("Gracias por usar Cita Plus, " + nombre.title() + ". ¡Hasta luego!")
                salir = True
            else:
                print("Opción no válida. Elige un número del 1 al 5.")


# El programa arranca aquí
if __name__ == "__main__":
    main()
