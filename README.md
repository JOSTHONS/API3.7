# API Rest de Estudiantes con Flask 🎓

Esta es una API RESTful desarrollada en **Python** usando el micro-framework **Flask** y **SQLAlchemy** (con una base de datos local SQLite). Su propósito principal es permitir el registro y la consulta de estudiantes de manera sencilla.

## 🚀 Tecnologías Utilizadas
- **Python 3.x**
- **Flask** (Framework para la API)
- **Flask-SQLAlchemy** (ORM para interactuar con la base de datos)
- **SQLite** (Base de datos ligera)

---

## ⚙️ Instalación y Configuración Local

Sigue estos pasos para correr el proyecto en tu máquina:

### 1. Clonar el repositorio
```bash
git clone https://github.com/JOSTHONS/API3.7.git
cd API3.7
```

### 2. Crear y activar el entorno virtual
Es recomendable usar un entorno virtual para no afectar otras instalaciones de Python.
```bash
python -m venv .venv
# En Windows:
.\.venv\Scripts\activate
# En Mac/Linux:
source .venv/bin/activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Ejecutar el servidor
La primera vez que lo corras, la base de datos `estudiantes.db` se creará automáticamente en la carpeta.
```bash
python app.py
```
> La API estará corriendo en `http://127.0.0.1:5000`

---

## 📡 Endpoints (Rutas de la API)

La API cuenta con dos operaciones principales: Registrar (POST) y Consultar (GET).

### 1. Registrar un Estudiante (POST `/estudiantes`)
Este endpoint recibe datos en formato JSON para crear y guardar un nuevo estudiante en la base de datos.
- **Ruta:** `http://127.0.0.1:5000/estudiantes`
- **Cuerpo requerido (JSON):**
  ```json
  {
      "nombre": "Ana Perez",
      "carrera": "Ingenieria en Sistemas",
      "semestre": 5
  }
  ```

**Demostración en Postman:**
![Demostración POST](Captura%201%20postman.png)
*(Aquí se muestra cómo ingresamos el JSON y la API responde con un `201 Created` y el mensaje de éxito).*

---

### 2. Consultar todos los Estudiantes (GET `/estudiantes`)
Este endpoint extrae la información de la base de datos y la devuelve en forma de lista.
- **Ruta:** `http://127.0.0.1:5000/estudiantes`
- **No requiere enviar ningún cuerpo o dato adicional.**

**Demostración en Postman:**
![Demostración GET](captura%202%20postman%20.png)
*(Aquí se muestra cómo la API devuelve un código `200 OK` junto con la lista completa de todos los alumnos registrados).*

---

## 💡 Cómo funciona la Base de Datos
El proyecto utiliza **SQLite** para que no requieras servidores externos complejos. En el archivo `app.py`, la clase `Estudiante` define el **Modelo**, mapeando las columnas de la tabla (ID, nombre, carrera y semestre) en código Python.

---
Elaborado para la asignatura / práctica de API con validación de bases de datos.
