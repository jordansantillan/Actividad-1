/**
 * Middleware de validación para los casos de rescate
 */
const { check, validationResult } = require('express-validator');

const CATEGORIAS = ['perros', 'gatos', 'fauna-silvestre'];
const URGENCIAS = ['alta', 'media', 'baja'];
const ESTADOS = ['pendiente', 'en-atencion', 'resuelto', 'cerrado'];

// Reglas para crear un caso (POST): todos los campos son obligatorios
const reglasCrear = [
  check('titulo')
    .notEmpty().withMessage('El título es obligatorio')
    .isLength({ max: 120 }).withMessage('El título no puede superar los 120 caracteres'),
  check('categoria')
    .notEmpty().withMessage('La categoría es obligatoria')
    .isIn(CATEGORIAS).withMessage('Categoría inválida (perros, gatos, fauna-silvestre)'),
  check('descripcion')
    .notEmpty().withMessage('La descripción es obligatoria'),
  check('ubicacion')
    .notEmpty().withMessage('La ubicación es obligatoria'),
  check('nivel_urgencia')
    .notEmpty().withMessage('El nivel de urgencia es obligatorio')
    .isIn(URGENCIAS).withMessage('Nivel de urgencia inválido (alta, media, baja)'),
  check('estado')
    .optional()
    .isIn(ESTADOS).withMessage('Estado inválido (pendiente, en-atencion, resuelto, cerrado)'),
];

// Reglas para actualizar un caso (PUT): los campos son opcionales
const reglasActualizar = [
  check('titulo')
    .optional()
    .notEmpty().withMessage('El título no puede estar vacío')
    .isLength({ max: 120 }).withMessage('El título no puede superar los 120 caracteres'),
  check('categoria')
    .optional()
    .isIn(CATEGORIAS).withMessage('Categoría inválida (perros, gatos, fauna-silvestre)'),
  check('descripcion')
    .optional()
    .notEmpty().withMessage('La descripción no puede estar vacía'),
  check('ubicacion')
    .optional()
    .notEmpty().withMessage('La ubicación no puede estar vacía'),
  check('nivel_urgencia')
    .optional()
    .isIn(URGENCIAS).withMessage('Nivel de urgencia inválido (alta, media, baja)'),
  check('estado')
    .optional()
    .isIn(ESTADOS).withMessage('Estado inválido (pendiente, en-atencion, resuelto, cerrado)'),
];

/**
 * Ejecuta las reglas y devuelve 400 si hay errores de validación.
 */
function validarCaso(req, res, next) {
  const errors = validationResult(req);
  if (!errors.isEmpty()) {
    return res.status(400).json({
      success: false,
      error: 'Error de validación',
      errors: errors.array(),
    });
  }
  next();
}

module.exports = { reglasCrear, reglasActualizar, validarCaso, CATEGORIAS, URGENCIAS, ESTADOS };
