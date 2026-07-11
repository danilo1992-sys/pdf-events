# 📄 **pdf-events**

> **FastAPI** + **FPDF2** para generar PDFs dinámicos de eventos con agenda, lista de canciones y notas.

---

## 🔍 Descripción

`pdf-events` es un micro‑servicio REST que expone un endpoint **/generate‑pdf**.  
Toma un objeto JSON con los datos de un evento (`nombre`, `fecha`, `dirección`, `agenda`, `playlist`, etc.) y devuelve automáticamente un PDF bien formateado que incluye:

| Sección | Contenido |
|---|---|
| **Encabezado** | Nombre del evento en color verde 🎉 |
| **Pie** | Número de página |
| **** | Fecha, dirección, descripción |
| **Agenda** | Lista de actividades con horas en formato HH:MM |
| **Playlist** | Álbumas de canciones con título y artista |
| **Actividades (Notas)** | Notas o recordatorios adicionales |

El servicio está construido con **FastAPI** para la API, *FPDF2* para la generación de PDF y *Uvicorn* como servidor ASGIATIVO. Además, el código se mantiene en español y sigue buenas prácticas de tipado y tipos con *Pydantic*.

---

## ⚙️ Características

| ✅ Genera PDFs por solicitud POST | ✅ Display de metadata (nombre, fecha…) | ✅ Sección de agenda (horarios formateados) | ✅ Playlist incl. título y#+artist | ✅ Notas adicionales | ✅ Personalización de colores | ✅ Envío directo como attachment |
|---|---|---|---|---|---|---|---|

---

## 📦 Instalación

```bash
# 1️⃣ Clona el repositorio
git clone https://github.com/tuusuario/pdf-events.git
cd pdf-events

# 2️⃣ Crear y activar un entorno virtual (opcional pero recomendado)
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate

# 3️⃣ Instalar dependencias
pip install .

# 4️⃣ (Opcional) Instalar dependencias de desarrollo y pruebas
pip install .[dev]   # run‑pyproject.xml y test libraries
```

> **Nota**: El proyecto requiere **Python ≥ 3.14**. Si tu versión actual es menor, actualízala antes de instalar.

---

## ▶️ Uso rápido

```bash
# 1️⃣ Ejecuta el servidor
uvicorn main:app --reload

# 2️⃣ Envíales una petición POST con JSON (ejemplo)
curl -X POST http://localhost:8000/generate-pdf \
     -H "Content-Type: application/json" \
     -d '{
           "id":"123",
           "nombre":"Concierto de Verano",
           "fecha":"2024-08-15",
           "direccion":"Parque Central",
           "descripcion":"Concierto con artistas locales y DJ.",
           "actividades":[
             {"hora":"18.30","actividad":"Apert uda"},
             {"hora":"20:00","actividad":"Act #1"},
             {"hora":"23:00","actividad":"Act #2"}
           ],
           "playlist":[
             {"titulo":"Cancion 1","artista":"Artista A"},
             {"titulo":"Cancion 2","artista":"Artista B"}
           ],
           "anotaciones":[
             {"hora":"22:00","actividad":"Descanso corto"}
           ]
         }' --output evento.pdf

# 3️⃣ Abre evento.pdf y revisa el resultado
```

### Entra a la documentación automática

```bash
# Navega a http://localhost:8000/docs
```

`FastAPI` genera Swagger UI con ejemplos y valid मुक के.

---

## 📂 Estructura de carpetas

```
pdf-events/
├─ comoponets/
│  └─ pdf.py            # Generación de PDF
├─ main.py              # API
├─ pyproject.toml
└─ README.md
```

---

## 📦 Dependencias

- `fastapi >= 0.139.0`
- `fpdf2 >= 2.8.0`
- `httpx >= 0.28.1`
- `uvicorn >= 0.51.0`

Todas están declaradas en **pyproject.toml** y se instalan automáticamente.

---

## 🤝 Cómo contribuir

1. ** जाता**.  
2. Haz tu *branch* (`feature/nueva-funcion`).
3. Envía un *pull request*, incluye pruebas o ejemplos de uso donde sea pertinente.
4. Se agradece la documentación actualizada cuando cambies la API.

---

## 📜 Licencia

MIT License – Consulte el fichero `LICENSE`.

---

## 📊 Badges

![PyPI Version](https://img.shields.io/pypi/v/pdf-events?logo=pypi&label=PyPI)
![Python Version](https://img.shields.io/badge/python-3.14%2B-3776AB?logo=python)
![License](https://img.shields.io/badge/license-MIT-green)

---