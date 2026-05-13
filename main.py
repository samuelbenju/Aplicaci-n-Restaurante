from datetime import datetime
from pathlib import Path

ARCHIVO_MESAS = Path("mesas.txt")
ARCHIVO_RESERVAS = Path("reservas.txt")

FORMATO_FECHA = "%Y-%m-%d"
HORAS_VALIDAS = [f"{h:02d}:00" for h in range(10, 23)]  # 10:00 a 22:00


class Mesa:
    def __init__(self, numero: int, capacidad: int):
        self.numero = numero
        self.capacidad = capacidad

    def __str__(self):
        return f"Mesa {self.numero} - Capacidad: {self.capacidad} personas"


class Reserva:
    def __init__(self, codigo: int, cliente: str, documento: str, telefono: str,
                 fecha: str, hora: str, personas: int, mesa: int):
        self.codigo = codigo
        self.cliente = cliente
        self.documento = documento
        self.telefono = telefono
        self.fecha = fecha
        self.hora = hora
        self.personas = personas
        self.mesa = mesa

    def a_linea(self):
        return f"{self.codigo};{self.cliente};{self.documento};{self.telefono};{self.fecha};{self.hora};{self.personas};{self.mesa}"

    @staticmethod
    def desde_linea(linea: str):
        partes = linea.strip().split(";")
        if len(partes) != 8:
            return None
        return Reserva(
            int(partes[0]), partes[1], partes[2], partes[3],
            partes[4], partes[5], int(partes[6]), int(partes[7])
        )

    def __str__(self):
        return (f"Código: {self.codigo} | Cliente: {self.cliente} | Doc: {self.documento} | "
                f"Tel: {self.telefono} | Fecha: {self.fecha} | Hora: {self.hora} | "
                f"Personas: {self.personas} | Mesa: {self.mesa}")


def inicializar_archivos():
    """Crea los archivos base si no existen."""
    if not ARCHIVO_MESAS.exists():
        # Formato: numero,capacidad
        ARCHIVO_MESAS.write_text("1,2\n2,4\n3,4\n4,6\n5,8\n", encoding="utf-8")

    if not ARCHIVO_RESERVAS.exists():
        ARCHIVO_RESERVAS.write_text("", encoding="utf-8")


def cargar_mesas():
    mesas = []
    try:
        for linea in ARCHIVO_MESAS.read_text(encoding="utf-8").splitlines():
            linea = linea.strip()
            if not linea:
                continue

            # Acepta mesas en formato "1,4" o también formato antiguo "3,2 1,4 2,6"
            tokens = linea.replace(" ", "\n").splitlines()
            for token in tokens:
                if "," in token:
                    numero, capacidad = token.split(",", 1)
                    mesas.append(Mesa(int(numero.strip()), int(capacidad.strip())))
    except Exception as error:
        print(f"Error leyendo mesas.txt: {error}")

    return sorted(mesas, key=lambda m: m.numero)


def guardar_mesas(mesas):
    contenido = "\n".join(f"{m.numero},{m.capacidad}" for m in sorted(mesas, key=lambda x: x.numero))
    ARCHIVO_MESAS.write_text(contenido + "\n", encoding="utf-8")


def cargar_reservas():
    reservas = []
    try:
        for linea in ARCHIVO_RESERVAS.read_text(encoding="utf-8").splitlines():
            if linea.strip():
                reserva = Reserva.desde_linea(linea)
                if reserva:
                    reservas.append(reserva)
    except Exception as error:
        print(f"Error leyendo reservas.txt: {error}")
    return reservas


def guardar_reservas(reservas):
    contenido = "\n".join(r.a_linea() for r in reservas)
    ARCHIVO_RESERVAS.write_text(contenido + ("\n" if contenido else ""), encoding="utf-8")


def pedir_entero(mensaje, minimo=None, maximo=None):
    while True:
        valor = input(mensaje).strip()
        try:
            numero = int(valor)
            if minimo is not None and numero < minimo:
                print(f"Debe ser mayor o igual a {minimo}.")
                continue
            if maximo is not None and numero > maximo:
                print(f"Debe ser menor o igual a {maximo}.")
                continue
            return numero
        except ValueError:
            print("Ingrese un número válido.")


def pedir_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("Este campo no puede estar vacío.")


def pedir_fecha():
    while True:
        fecha = input("Fecha de la reserva (AAAA-MM-DD): ").strip()
        try:
            datetime.strptime(fecha, FORMATO_FECHA)
            return fecha
        except ValueError:
            print("Fecha inválida. Ejemplo correcto: 2026-05-13")


def pedir_hora():
    while True:
        hora = input("Hora de la reserva (10:00 a 22:00, formato HH:00): ").strip()
        if hora in HORAS_VALIDAS:
            return hora
        print("Hora inválida. Use una hora exacta entre 10:00 y 22:00.")


def obtener_siguiente_codigo(reservas):
    if not reservas:
        return 1
    return max(r.codigo for r in reservas) + 1


def mesa_ocupada(reservas, numero_mesa, fecha, hora):
    return any(r.mesa == numero_mesa and r.fecha == fecha and r.hora == hora for r in reservas)


def buscar_mesa_disponible(mesas, reservas, personas, fecha, hora):
    mesas_aptas = [m for m in mesas if m.capacidad >= personas]
    mesas_aptas.sort(key=lambda m: m.capacidad)

    for mesa in mesas_aptas:
        if not mesa_ocupada(reservas, mesa.numero, fecha, hora):
            return mesa
    return None


def listar_mesas():
    mesas = cargar_mesas()
    print("\n--- MESAS REGISTRADAS ---")
    if not mesas:
        print("No hay mesas registradas.")
    else:
        for mesa in mesas:
            print(mesa)


def listar_reservas():
    reservas = cargar_reservas()
    print("\n--- RESERVAS REGISTRADAS ---")
    if not reservas:
        print("No hay reservas registradas.")
    else:
        for reserva in sorted(reservas, key=lambda r: (r.fecha, r.hora, r.mesa)):
            print(reserva)


def consultar_disponibilidad():
    mesas = cargar_mesas()
    reservas = cargar_reservas()

    fecha = pedir_fecha()
    hora = pedir_hora()
    personas = pedir_entero("Cantidad de personas: ", minimo=1)

    print("\n--- MESAS DISPONIBLES ---")
    disponibles = [
        m for m in mesas
        if m.capacidad >= personas and not mesa_ocupada(reservas, m.numero, fecha, hora)
    ]

    if not disponibles:
        print("No hay mesas disponibles para esos datos.")
    else:
        for mesa in disponibles:
            print(mesa)


def crear_reserva():
    mesas = cargar_mesas()
    reservas = cargar_reservas()

    if not mesas:
        print("No hay mesas registradas. Primero debe registrar una mesa.")
        return

    print("\n--- CREAR RESERVA ---")
    cliente = pedir_texto("Nombre del cliente: ")
    documento = pedir_texto("Documento: ")
    telefono = pedir_texto("Teléfono: ")
    fecha = pedir_fecha()
    hora = pedir_hora()
    personas = pedir_entero("Cantidad de personas: ", minimo=1)

    mesa = buscar_mesa_disponible(mesas, reservas, personas, fecha, hora)

    if mesa is None:
        print("No hay mesa disponible con capacidad suficiente para esa fecha y hora.")
        return

    codigo = obtener_siguiente_codigo(reservas)
    nueva = Reserva(codigo, cliente, documento, telefono, fecha, hora, personas, mesa.numero)
    reservas.append(nueva)
    guardar_reservas(reservas)

    print("\nReserva creada exitosamente.")
    print(nueva)


def cancelar_reserva():
    reservas = cargar_reservas()

    if not reservas:
        print("No hay reservas para cancelar.")
        return

    listar_reservas()
    codigo = pedir_entero("\nIngrese el código de la reserva a cancelar: ", minimo=1)

    reserva = next((r for r in reservas if r.codigo == codigo), None)

    if reserva is None:
        print("No existe una reserva con ese código.")
        return

    reservas = [r for r in reservas if r.codigo != codigo]
    guardar_reservas(reservas)
    print("Reserva cancelada exitosamente.")


def buscar_reserva():
    reservas = cargar_reservas()

    if not reservas:
        print("No hay reservas registradas.")
        return

    criterio = pedir_texto("Ingrese documento, nombre o código de reserva: ").lower()
    resultados = []

    for r in reservas:
        if (criterio in r.cliente.lower()
                or criterio == r.documento.lower()
                or criterio == str(r.codigo)):
            resultados.append(r)

    print("\n--- RESULTADOS ---")
    if not resultados:
        print("No se encontraron reservas.")
    else:
        for r in resultados:
            print(r)


def agregar_mesa():
    mesas = cargar_mesas()
    print("\n--- AGREGAR MESA ---")
    numero = pedir_entero("Número de mesa: ", minimo=1)

    if any(m.numero == numero for m in mesas):
        print("Ya existe una mesa con ese número.")
        return

    capacidad = pedir_entero("Capacidad de la mesa: ", minimo=1)
    mesas.append(Mesa(numero, capacidad))
    guardar_mesas(mesas)
    print("Mesa agregada exitosamente.")


def eliminar_mesa():
    mesas = cargar_mesas()
    reservas = cargar_reservas()

    if not mesas:
        print("No hay mesas registradas.")
        return

    listar_mesas()
    numero = pedir_entero("\nNúmero de mesa a eliminar: ", minimo=1)

    if any(r.mesa == numero for r in reservas):
        print("No se puede eliminar: la mesa tiene reservas registradas.")
        return

    nuevas_mesas = [m for m in mesas if m.numero != numero]

    if len(nuevas_mesas) == len(mesas):
        print("No existe una mesa con ese número.")
        return

    guardar_mesas(nuevas_mesas)
    print("Mesa eliminada exitosamente.")


def menu():
    inicializar_archivos()

    while True:
        print("\n====================================")
        print(" SISTEMA DE RESERVAS DE RESTAURANTE ")
        print("====================================")
        print("1. Listar mesas")
        print("2. Consultar disponibilidad")
        print("3. Crear reserva")
        print("4. Listar reservas")
        print("5. Buscar reserva")
        print("6. Cancelar reserva")
        print("7. Agregar mesa")
        print("8. Eliminar mesa")
        print("9. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            listar_mesas()
        elif opcion == "2":
            consultar_disponibilidad()
        elif opcion == "3":
            crear_reserva()
        elif opcion == "4":
            listar_reservas()
        elif opcion == "5":
            buscar_reserva()
        elif opcion == "6":
            cancelar_reserva()
        elif opcion == "7":
            agregar_mesa()
        elif opcion == "8":
            eliminar_mesa()
        elif opcion == "9":
            print("Gracias por usar el sistema.")
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    menu()
