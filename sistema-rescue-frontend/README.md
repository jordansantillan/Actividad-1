# Refugio Huellitas — SPA Angular (Actividad 9)

Frontend SPA desarrollado con **Angular 22** que consume la **API REST de la Actividad 8**
(Node.js + Express + MongoDB) para gestionar los casos de rescate del Refugio Huellitas.

## Módulos de la SPA

| Ruta | Componente | Función | Endpoints que consume |
| --- | --- | --- | --- |
| `/dashboard` | `DashboardComponent` | Panel de control: estadísticas en vivo, estado de la API y últimos casos. | `GET /api/salud`, `GET /api/casos` |
| `/reportar` | `FormularioComponent` | Formulario reactivo para registrar un caso nuevo. | `POST /api/casos` |
| `/editar/:id` | `FormularioComponent` | Reutiliza el formulario para editar un caso existente. | `GET /api/casos/:id`, `PUT /api/casos/:id` |
| `/rescates` | `ListaComponent` | Listado con búsqueda, filtros (categoría, urgencia, estado), edición y eliminación. | `GET /api/casos`, `DELETE /api/casos/:id` |

## Arquitectura del frontend

```
src/
├── environments/
│   ├── environment.ts               # Desarrollo: http://localhost:3000/api
│   └── environment.production.ts    # Producción: /api (proxy en Vercel hacia Render)
└── app/
    ├── app.ts / app.html            # Shell: cabecera, navegación, router-outlet y pie
    ├── app.config.ts                # provideRouter + provideHttpClient(withFetch())
    ├── app.routes.ts                # Rutas con carga diferida (lazy loading)
    ├── core/http-error.ts           # Traducción de errores HTTP a mensajes legibles
    ├── models/
    │   ├── caso.model.ts            # Interfaces Caso, CasoPayload, RespuestaApi, SaludApi
    │   └── caso-ui.ts               # Etiquetas, badges, iconos y formato de fechas
    ├── services/casos.service.ts    # HttpClient + Observables hacia la API REST
    └── pages/
        ├── dashboard/               # Componente Dashboard
        ├── formulario/              # Componente Formulario (crear y editar)
        └── lista/                   # Componente Lista
```

- **Standalone components** y **signals** (`signal`, `computed`) para el estado reactivo.
- **Reactive Forms** con validaciones (título, categoría, ubicación, urgencia y descripción).
- **HttpClient** con `Observables` de RxJS y `forkJoin` en el dashboard.
- Estilos reutilizados del UI Kit de la Actividad 5 (`src/styles.css`).

## Ejecutar en local

Requisitos: Node.js 20+ y el backend de la Actividad 8 en el puerto `3000`.

```powershell
# Terminal 1: backend (API REST en http://localhost:3000)
cd C:\Users\syoyo\Downloads\opencode\Desarrollo_infomatico\actividad_5
npm install
npm start

# Terminal 2: frontend Angular (http://localhost:4200)
cd C:\Users\syoyo\Downloads\opencode\Desarrollo_infomatico\actividad_5\sistema-rescue-frontend
npm install
npm start
```

Abre <http://localhost:4200>. Si el backend local no encuentra MongoDB, la API sigue
funcionando con el almacenamiento en memoria de respaldo.

## Compilar para producción

```powershell
npm run build
```

El resultado queda en `dist/sistema-rescue-frontend/browser`. En producción la SPA llama a
`/api/...` (ver `environment.production.ts`); en Vercel, `vercel.json` reenvía esas peticiones
al backend público de Render.

## Despliegue en la nube

### 1. MongoDB Atlas

1. Crear una cuenta gratuita en <https://www.mongodb.com/cloud/atlas> y un clúster **M0 Free**.
2. En **Database Access**, crear un usuario con contraseña.
3. En **Network Access**, permitir `0.0.0.0/0` (necesario para Render).
4. Copiar la cadena de conexión:
   `mongodb+srv://USUARIO:CONTRASENA@cluster0.xxxxx.mongodb.net/sistema-rescate?retryWrites=true&w=majority`

### 2. Backend en Render

1. Crear un **Web Service** conectado al repositorio de GitHub.
2. Root Directory: la carpeta del backend (raíz del repo `Actividad-1`).
3. Build Command: `npm install` · Start Command: `npm start`.
4. Variables de entorno:
   - `MONGODB_URI` = cadena de conexión de Atlas.
   - `PORT` = Render lo asigna automáticamente (el backend usa `process.env.PORT`).
5. Verificar: `https://TU-BACKEND.onrender.com/api/salud` debe responder
   `"baseDatos":"MongoDB"`.

### 3. Frontend en Vercel

1. Importar el repositorio en <https://vercel.com>.
2. Root Directory: `sistema-rescue-frontend`.
3. Framework preset: **Angular** (Build Command `npm run build`, Output Directory
   `dist/sistema-rescue-frontend/browser`).
4. En `vercel.json`, reemplazar `TU-BACKEND.onrender.com` por el dominio real de Render.
5. Desplegar y probar la URL pública.

## Evidencias locales

Las capturas del sistema funcionando están en `../evidencias_actividad9/`.
