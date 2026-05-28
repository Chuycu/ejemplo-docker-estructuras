#  Sistema de Procesamiento de Órdenes

Sistema que simula procesamiento de órdenes usando **Cola (FIFO)**, desarrollado con **POO**, **SQLite** y **Streamlit**, ejecutado en **Docker**.

---

##  Características

- Procesamiento FIFO con estructura de **Cola**
- Persistencia con **SQLite** (`orders.db`)
- Interfaz web con **Streamlit**
- Arquitectura POO en 3 capas: modelos, base de datos, UI
- Contenedor Docker listo para usar

---

##  Estructura del Proyecto

```
docker-ejemplo/
├── Dockerfile
├── requirements.txt
├── app.py          # Interfaz Streamlit (UI)
├── database.py     # Capa de acceso a datos (SQLite)
├── models.py       # Clases Orden y ColaOrdenes (POO)
└── orders.db       # Base de datos (se crea automáticamente)
```

---

##  Arquitectura

| Archivo | Clase | Responsabilidad |
|---|---|---|
| `models.py` | `Orden`, `ColaOrdenes` | Lógica de negocio FIFO |
| `database.py` | `OrderDatabase` | CRUD sobre SQLite |
| `app.py` | — | UI Streamlit + estado de sesión |

---

##  Cómo Ejecutarlo

### Paso 1: Construir la imagen

```bash
docker build --no-cache -t sistema-ordenes-poo .
```

### Paso 2: Ejecutar el contenedor

```bash
docker run -it --rm \
  -p 8501:8501 \
  -v "$(pwd)/orders.db:/app/orders.db" \
  sistema-ordenes-poo
```

> En Windows PowerShell reemplaza `$(pwd)` por `${PWD}`.

### Paso 3: Abrir la aplicación

```
http://localhost:8501
```

---

## Uso

1. **Nueva Orden** — escribe descripción en el panel lateral y presiona *Agregar al Sistema*
2. **Procesar** — presiona *Procesar Siguiente Orden* para atender la orden más antigua (FIFO)
3. **Historial** — tabla inferior muestra todas las órdenes con su estado

---