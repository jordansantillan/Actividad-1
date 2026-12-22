/**
 * Servidor Backend - Sistema de Control de Rescate
 * Node.js con Express y almacenamiento en memoria (fallback sin MongoDB)
 * API RESTful para gestión de casos de rescate
 */

// Dependencias
const express = require('express');
const cors = require('cors');
const bodyParser = require('body-parser');

// Configuración de la aplicación
const app = express();
const PORT = process.env.PORT || 3000;

// Middlewares
app.use(cors());
app.use(bodyParser.json());
app.use(bodyParser.urlencoded({ extended: true }));

// Almacenamiento en memoria para casos de rescate
// Este es un fallback cuando MongoDB no está disponible
const casosMemoria = {
  datos: [],
  generarId: function() {
    return 'R-' + Math.random().toString(36).substr(2, 6).toUpperCase();
  }
};

// Modelo simulado cuando no hay MongoDB
const { check, validationResult } = require('express-validator');

// Middleware de validación
const validarCampos = [
  check('titulo')
    .notEmpty().withMessage('El título es obligatorio')
    .isLength({ max: 120 }).withMessage('El título no puede tener más de 120 caracteres'),
  check('categoria')
    .notEmpty().withMessage('La categoría es obligatoria')
    .isIn(['perros', 'gatos', 'fauna-silvestre']).withMessage('Categoría inválida'),
  check('descripcion')
    .notEmpty().withMessage('La descripción es obligatoria'),
  check('ubicacion')
    .notEmpty().withMessage('La ubicación es obligatoria'),
  check('nivel_urgencia')
    .notEmpty().withMessage('El nivel de urgencia es obligatorio')
    .isIn(['alta', 'media', 'baja']).withMessage('Nivel de urgencia inválido'),
];

// ==========================================
// ENDPOINTS RESTful - CRUD Operations
// ==========================================

// GET - Obtener todos los casos
app.get('/api/casos', (req, res) => {
  try {
    res.json({
      success: true,
      count: casosMemoria.datos.length,
      data: casosMemoria.datos,
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      error: error.message,
    });
  }
});

// GET - Obtener un caso por ID
app.get('/api/casos/:id', (req, res) => {
  try {
    const caso = casosMemoria.datos.find(c => c.id === req.params.id);
    if (!caso) {
      return res.status(404).json({
        success: false,
        error: 'Caso no encontrado',
      });
    }
    res.json({
      success: true,
      data: caso,
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      error: error.message,
    });
  }
});

// POST - Crear un nuevo caso
app.post('/api/casos', validarCampos, (req, res) => {
  // Obtener resultados de validación
  const errors = validationResult(req);
  if (!errors.isEmpty()) {
    return res.status(400).json({
      success: false,
      errors: errors.array(),
    });
  }

  try {
    const nuevoCaso = {
      id: casosMemoria.generarId(),
      titulo: req.body.titulo,
      categoria: req.body.categoria,
      descripcion: req.body.descripcion,
      ubicacion: req.body.ubicacion,
      nivel_urgencia: req.body.nivel_urgencia,
      estado: req.body.estado || 'pendiente',
      fecha_registro: new Date(),
      fecha_actualizacion: new Date(),
    };

    casosMemoria.datos.push(nuevoCaso);
    res.status(201).json({
      success: true,
      data: nuevoCaso,
      message: 'Caso creado exitosamente',
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      error: error.message,
    });
  }
});

// PUT - Actualizar un caso por ID
app.put('/api/casos/:id', validarCampos, (req, res) => {
  // Obtener resultados de validación
  const errors = validationResult(req);
  if (!errors.isEmpty()) {
    return res.status(400).json({
      success: false,
      errors: errors.array(),
    });
  }

  try {
    const indice = casosMemoria.datos.findIndex(c => c.id === req.params.id);
    if (indice === -1) {
      return res.status(404).json({
        success: false,
        error: 'Caso no encontrado',
      });
    }

    const casoActualizado = {
      ...casosMemoria.datos[indice],
      titulo: req.body.titulo,
      categoria: req.body.categoria,
      descripcion: req.body.descripcion,
      ubicacion: req.body.ubicacion,
      nivel_urgencia: req.body.nivel_urgencia,
      estado: req.body.estado,
      fecha_actualizacion: new Date(),
    };

    casosMemoria.datos[indice] = casoActualizado;

    res.json({
      success: true,
      data: casoActualizado,
      message: 'Caso actualizado exitosamente',
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      error: error.message,
    });
  }
});

// DELETE - Eliminar un caso por ID
app.delete('/api/casos/:id', (req, res) => {
  try {
    const indice = casosMemoria.datos.findIndex(c => c.id === req.params.id);
    if (indice === -1) {
      return res.status(404).json({
        success: false,
        error: 'Caso no encontrado',
      });
    }

    casosMemoria.datos.splice(indice, 1);

    res.json({
      success: true,
      data: {},
      message: 'Caso eliminado exitosamente',
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      error: error.message,
    });
  }
});

// Health check endpoint
app.get('/api/salud', (req, res) => {
  res.json({
    success: true,
    message: 'API del Sistema de Control de Rescate funcionando correctamente',
    timestamp: new Date(),
    almacenamiento: 'memoria',
    totalCasos: casosMemoria.datos.length,
  });
});

// Página de documentación de la API
app.get('/api/docs', (req, res) => {
  const docs = `
  <h1>API Documentation - Sistema de Control de Rescate</h1>
  <p>Base URL: http://localhost:3000/api</p>
  <h2>Endpoints Disponibles:</h2>
  <ul>
    <li><b>GET /api/casos</b> - Obtener todos los casos de rescate</li>
    <li><b>GET /api/casos/:id</b> - Obtener un caso específico por ID</li>
    <li><b>POST /api/casos</b> - Crear un nuevo caso de rescate</li>
    <li><b>PUT /api/casos/:id</b> - Actualizar un caso existente</li>
    <li><b>DELETE /api/casos/:id</b> - Eliminar un caso</li>
    <li><b>GET /api/salud</b> - Health check del servidor</li>
    <li><b>GET /api/docs</b> - Esta documentación</li>
  </ul>
  <h2>Ejemplo POST (cURL):</h2>
  <pre>curl -X POST http://localhost:3000/api/casos \\
    -H "Content-Type: application/json" \\
    -d '{"titulo":"Perro herido en la Avenida Universitaria","categoria":"perros","descripcion":"Herida en pata delantera","ubicacion":"Avenida Universitaria","nivel_urgencia":"alta"}'</pre>
  `;
  res.send(docs);
});

// Manejo de rutas no definidas
app.use((req, res) => {
  res.status(404).json({
    success: false,
    error: 'Ruta no encontrada',
  });
});

// Manejo global de errores
app.use((err, req, res, next) => {
  console.error('Error inesperado:', err.stack);
  res.status(500).json({
    success: false,
    error: 'Error interno del servidor',
    message: process.env.NODE_ENV === 'development' ? err.message : 'Error desconocido',
  });
});

// Iniciar servidor
const server = app.listen(PORT, () => {
  console.log(`🚀 ServidorBackend corriendo en http://localhost:${PORT}`);
  console.log(`📚 API endpoints disponibles:`);
  console.log(`   GET    /api/casos - Obtener todos los casos`);
  console.log(`   GET    /api/casos/:id - Obtener un caso por ID`);
  console.log(`   POST   /api/casos - Crear un nuevo caso`);
  console.log(`   PUT    /api/casos/:id - Actualizar un caso`);
  console.log(`   DELETE /api/casos/:id - Eliminar un caso`);
  console.log(`   GET    /api/salud - Health check`);
  console.log(`   GET    /api/docs - Documentación de la API`);
});

module.exports = app; // Para testing export