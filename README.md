# Sistema de Reservas de Restaurante

Proyecto en Python por consola para gestionar mesas y reservas de un restaurante.

## Funcionalidades

- Listar mesas.
- Consultar disponibilidad por fecha, hora y número de personas.
- Crear reservas automáticamente asignando la mesa disponible más adecuada.
- Listar reservas.
- Buscar reservas por nombre, documento o código.
- Cancelar reservas.
- Agregar mesas.
- Eliminar mesas sin reservas asociadas.
- Guardar información en archivos `.txt`.

## Archivos principales

- `main.py`: programa principal.
- `mesas.txt`: base de datos simple de mesas.
- `reservas.txt`: base de datos simple de reservas.
- `README.md`: explicación del proyecto.

## Cómo ejecutar

Abra una terminal dentro de la carpeta `Proyecto Python` y ejecute:

```bash
python main.py
```

En algunos computadores puede ser:

```bash
py main.py
```

## Formato de datos

### mesas.txt

```txt
1,2
2,4
3,4
4,6
5,8
```

Formato:

```txt
numero_mesa,capacidad
```

### reservas.txt

Formato interno:

```txt
codigo;cliente;documento;telefono;fecha;hora;personas;mesa
```

Ejemplo:

```txt
1;Laura Pérez;10203040;3001234567;2026-05-13;19:00;4;2
```

## Requisitos

No necesita instalar librerías externas. Funciona con Python 3.
