# Watercheck Online

Proyecto universitario de tercer semestre de Ingeniería en Sistemas. Sistema de monitoreo de potabilidad del agua en tiempo real que combina un sensor físico Arduino con un backend y un dashboard web para registrar, visualizar y alertar sobre la calidad del agua en diferentes puntos de medición.

---

## ¿En qué consiste?

El sensor **Waterchecker** toma lecturas periódicas del agua midiendo **TDS (sólidos totales disueltos)** y **turbidez**. Esos datos llegan al backend, que los clasifica automáticamente en cinco niveles de calidad según los estándares de la OMS: **Excelente, Buena, Regular, Pobre e Inaceptable**.

Cuando un punto registra calidad deficiente (Pobre o Inaceptable), el sistema puede enviar una alerta por correo electrónico al responsable registrado, ya sea de forma automática o manual desde el dashboard.

El dashboard muestra un resumen general con gráfico de distribución de calidad, tabla con el estado actual de cada punto, y permite consultar el historial detallado de mediciones de cada uno.

---

## Tecnologías utilizadas

- **Backend:** Python con FastAPI
- **Base de datos:** SQLite con SQLAlchemy como ORM
- **Frontend:** HTML, CSS y JavaScript
- **Correo:** SMTP con Gmail y templates renderizados con Jinja2

---

## Variables de entorno

Para correr el proyecto es necesario crear un archivo `.env` en la raíz con las siguientes variables:

| Variable | Descripción |
|---|---|
| `DATABASE_URL` | URL de conexión a la base de datos. Ej: `sqlite:///./watercheck.db` |
| `SMTP_HOST` | Servidor SMTP. Para Gmail: `smtp.gmail.com` |
| `SMTP_PORT` | Puerto SMTP. Para Gmail: `587` |
| `SMTP_USER` | Dirección de correo desde la que se envían las alertas |
| `SMTP_PASSWORD` | Contraseña de aplicación de Google |

> **Importante sobre `SMTP_PASSWORD`:** no es la contraseña normal de la cuenta Gmail. Google requiere generar una **contraseña de aplicación** desde la configuración de seguridad de la cuenta.

---

## Endpoints de la API

| Método | Endpoint | Descripción |
|---|---|---|
| `PUT` | `/upsert-watercheck` | Recibe una medición del sensor y la persiste |
| `GET` | `/data-dashboard-main` | Datos de todos los puntos para la tabla principal |
| `GET` | `/data-mediciones/{id}` | Historial de mediciones de un punto específico |
| `GET` | `/standards-tds` | Estándares de calidad para la barra de referencia |
| `GET` | `/preview-email/{watercheck_id}/{medicion_id}` | Vista previa del correo en HTML |
| `POST` | `/send-email/{watercheck_id}/{medicion_id}` | Envía el correo al responsable del punto |

La documentación interactiva completa está disponible en `/docs` una vez iniciado el servidor.

---

## Estructura del proyecto

```
watercheck/
├── main.py                      # Punto de entrada FastAPI
├── requirements.txt
├── render.yaml                  # Configuración de despliegue
├── .env                         # Variables de entorno
├── .gitignore
│
├── db/
│   └── database.py              # Configuración SQLAlchemy
│   └── estandars.json           # Data para la tabla de estandares de potabilidad
│
├── models/
│   ├── schemas.py               # Modelos de base de datos
│   ├── request_models.py        # Modelos de entrada
│   └── response_models.py       # Modelos de respuesta
│
├── routers/
│   ├── endpoints.py             # Definición de endpoints REST
│   └── startup.py               # Datos iniciales al arrancar
│
├── services/
│   ├── watercheck_service.py    # Lógica de negocio principal
│   └── email_service.py         # Renderizado y envío de correos
│
└── static/                      # Frontend servido por FastAPI
    ├── index.html
    ├── email_template.html      # Template para correos
    ├── css/
    │   ├── styles.css
    └── js/
        ├── main.js
        ├── dashboard.js
        ├── apis.js
        ├── charts.js
        └── table.js
```

---

## Despliegue

El proyecto está alojado en [Render](https://render.com).

### ⚠️ El envío de correos no funciona en el despliegue de Render

A partir del **26 de septiembre de 2025**, Render bloqueó el tráfico saliente hacia los puertos SMTP (25, 465 y 587) en todos los servicios del **plan gratuito**. Esto significa que el sistema no puede enviar correos cuando está alojado en Render con el plan gratuito, independientemente de si el código y las credenciales son correctas.

El envío de correos funciona correctamente cuando el proyecto se ejecuta de forma **local**. Si se requiere que funcione en producción, la única solución dentro de Render es actualizar a un plan de pago.
