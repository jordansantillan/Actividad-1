/**
 * Rutas RESTful para los casos de rescate
 * Sistema de Control de Rescate - Actividad 8
 *
 * Las rutas delegan la lógica en el controlador (controllers/casosController.js)
 */
const express = require('express');
const router = express.Router();

const {
  obtenerCasos,
  obtenerCaso,
  crearCaso,
  actualizarCaso,
  eliminarCaso,
} = require('../controllers/casosController');

const {
  reglasCrear,
  reglasActualizar,
  validarCaso,
} = require('../middlewares/validarCaso');

// GET /api/casos - Obtener todos los casos
router.get('/', obtenerCasos);

// GET /api/casos/:id - Obtener un caso por ID
router.get('/:id', obtenerCaso);

// POST /api/casos - Crear un nuevo caso
router.post('/', reglasCrear, validarCaso, crearCaso);

// PUT /api/casos/:id - Actualizar un caso por ID
router.put('/:id', reglasActualizar, validarCaso, actualizarCaso);

// DELETE /api/casos/:id - Eliminar un caso por ID
router.delete('/:id', eliminarCaso);

module.exports = router;
