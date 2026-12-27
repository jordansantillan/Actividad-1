/**
 * Servidor Backend - Sistema de Control de Rescate
 * Actividad 8: Desarrollo del Backend y Base de Datos (API REST)
 *
 * Tecnologías: Node.js + Express + MongoDB (Mongoose)
 * - Base de datos: MongoDB (config/database.js)
 * - Modelos: models/Caso.js
 * - Controladores: controllers/casosController.js
 * - Rutas: routes/casos.js
 *
 * Variables de entorno:
 *   PORT        -> puerto del servidor (por defecto 3000)
 *   MONGODB_URI -> cadena de conexión a MongoDB
 *                  (por defecto mongodb://localhost:27017/sistema-rescate)
 */
const express = require('express');
const cors = require('cors');
const bodyParser = require('body-parser');

const { conectarDB, estaConectada } = require('./config/database');
const casoRoutes = require('./routes/casos');

// Configuración de la aplicación
const app = express();
const PORT = process.env.PORT || 3000;

// Middlewares globales
app.use(cors());
app.use(bodyParser.json());
app.use(bodyParser.urlencoded({ extended: true }));

// Rutas de la API REST
app.use('/api/casos', casoRoutes);

// Health check endpoint
app.get('/api/salud', (req, res) => {
  res.json({
    success: true,
    message: 'API del Sistema de Control de Rescate funcionando correctamente',
    timestamp: new Date(),
    baseDatos: estaConectada() ? 'MongoDB' : 'memoria (fallback)',
  });
});

// Documentación básica de la API
app.get('/api/docs', (req, res) => {
  res.json({
    nombre: 'API REST - Sistema de Control de Rescate',
    version: '1.0.0',
    baseUrl: `http://localhost:${PORT}/api`,
    endpoints: [
      { metodo: 'GET', ruta: '/api/casos', descripcion: 'Obtener todos los casos' },
      { metodo: 'GET', ruta: '/api/casos/:id', descripcion: 'Obtener un caso por ID' },
      { metodo: 'POST', ruta: '/api/casos', descripcion: 'Crear un nuevo caso' },
      { metodo: 'PUT', ruta: '/api/casos/:id', descripcion: 'Actualizar un caso' },
      { metodo: 'DELETE', ruta: '/api/casos/:id', descripcion: 'Eliminar un caso' },
      { metodo: 'GET', ruta: '/api/salud', descripcion: 'Health check del servidor' },
    ],
  });
});

// Manejo de rutas no definidas
app.use((req, res) => {
  res.status(404).json({ success: false, error: 'Ruta no encontrada' });
});

// Manejo global de errores
app.use((err, req, res, next) => {
  // Error de sintaxis en el cuerpo JSON enviado por el cliente
  if (err.type === 'entity.parse.failed') {
    return res.status(400).json({
      success: false,
      error: 'JSON inválido en el cuerpo de la petición',
    });
  }

  console.error('Error inesperado:', err.stack);
  res.status(500).json({
    success: false,
    error: 'Error interno del servidor',
    message: process.env.NODE_ENV === 'development' ? err.message : 'Error desconocido',
  });
});

// Iniciar servidor (conecta primero a MongoDB; si falla usa memoria)
async function iniciar() {
  await conectarDB();

  app.listen(PORT, () => {
    console.log(`Servidor backend corriendo en http://localhost:${PORT}`);
    console.log(`Base de datos: ${estaConectada() ? 'MongoDB' : 'memoria (fallback)'}`);
    console.log('Endpoints disponibles:');
    console.log('  GET    /api/casos      - Obtener todos los casos');
    console.log('  GET    /api/casos/:id  - Obtener un caso por ID');
    console.log('  POST   /api/casos      - Crear un nuevo caso');
    console.log('  PUT    /api/casos/:id  - Actualizar un caso');
    console.log('  DELETE /api/casos/:id  - Eliminar un caso');
    console.log('  GET    /api/salud      - Health check');
    console.log('  GET    /api/docs       - Documentación de la API');
  });
}

iniciar();

module.exports = app;
