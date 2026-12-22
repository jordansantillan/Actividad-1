/**
 * Controlador de Casos de Rescate
 * Sistema de Control de Rescate - Actividad 8
 *
 * Este controlador implementa las operaciones CRUD completas sobre los casos
 * de rescate. Trabaja con MongoDB (modelo Mongoose) cuando hay conexión
 * disponible y utiliza un almacenamiento en memoria como respaldo cuando
 * MongoDB no está disponible.
 */
const mongoose = require('mongoose');
const Caso = require('../models/Caso');

// ============================================================================
// Almacenamiento en memoria (fallback cuando MongoDB no está conectado)
// ============================================================================
const memoria = {
  casos: [],
  siguienteId: 1,
  generarId() {
    const id = 'R-' + String(this.siguienteId).padStart(3, '0');
    this.siguienteId += 1;
    return id;
  },
};

const usarMongo = () => mongoose.connection.readyState === 1;

// ============================================================================
// GET /api/casos - Obtener todos los casos
// ============================================================================
const obtenerCasos = async (req, res) => {
  try {
    if (usarMongo()) {
      const casos = await Caso.find().sort({ fecha_registro: -1 });
      return res.json({
        success: true,
        fuente: 'mongodb',
        count: casos.length,
        data: casos,
      });
    }

    return res.json({
      success: true,
      fuente: 'memoria',
      count: memoria.casos.length,
      data: memoria.casos,
    });
  } catch (error) {
    return res.status(500).json({ success: false, error: error.message });
  }
};

// ============================================================================
// GET /api/casos/:id - Obtener un caso por ID
// ============================================================================
const obtenerCaso = async (req, res) => {
  try {
    if (usarMongo()) {
      if (!mongoose.Types.ObjectId.isValid(req.params.id)) {
        return res.status(404).json({ success: false, error: 'Caso no encontrado' });
      }
      const caso = await Caso.findById(req.params.id);
      if (!caso) {
        return res.status(404).json({ success: false, error: 'Caso no encontrado' });
      }
      return res.json({ success: true, fuente: 'mongodb', data: caso });
    }

    const caso = memoria.casos.find((c) => c.id === req.params.id);
    if (!caso) {
      return res.status(404).json({ success: false, error: 'Caso no encontrado' });
    }
    return res.json({ success: true, fuente: 'memoria', data: caso });
  } catch (error) {
    return res.status(500).json({ success: false, error: error.message });
  }
};

// ============================================================================
// POST /api/casos - Crear un nuevo caso
// ============================================================================
const crearCaso = async (req, res) => {
  try {
    const datos = {
      titulo: req.body.titulo,
      categoria: req.body.categoria,
      descripcion: req.body.descripcion,
      ubicacion: req.body.ubicacion,
      nivel_urgencia: req.body.nivel_urgencia,
      estado: req.body.estado || 'pendiente',
    };

    if (usarMongo()) {
      const caso = new Caso(datos);
      const nuevoCaso = await caso.save();
      return res.status(201).json({
        success: true,
        fuente: 'mongodb',
        data: nuevoCaso,
        message: 'Caso creado exitosamente',
      });
    }

    const nuevoCaso = {
      id: memoria.generarId(),
      ...datos,
      fecha_registro: new Date(),
      fecha_actualizacion: new Date(),
    };
    memoria.casos.push(nuevoCaso);

    return res.status(201).json({
      success: true,
      fuente: 'memoria',
      data: nuevoCaso,
      message: 'Caso creado exitosamente',
    });
  } catch (error) {
    return res.status(400).json({ success: false, error: error.message });
  }
};

// ============================================================================
// PUT /api/casos/:id - Actualizar un caso por ID
// ============================================================================
const actualizarCaso = async (req, res) => {
  try {
    const campos = [
      'titulo',
      'categoria',
      'descripcion',
      'ubicacion',
      'nivel_urgencia',
      'estado',
    ];

    const cambios = {};
    campos.forEach((campo) => {
      if (req.body[campo] !== undefined) cambios[campo] = req.body[campo];
    });
    cambios.fecha_actualizacion = new Date();

    if (usarMongo()) {
      if (!mongoose.Types.ObjectId.isValid(req.params.id)) {
        return res.status(404).json({ success: false, error: 'Caso no encontrado' });
      }
      const casoActualizado = await Caso.findByIdAndUpdate(
        req.params.id,
        cambios,
        { returnDocument: 'after', runValidators: true }
      );
      if (!casoActualizado) {
        return res.status(404).json({ success: false, error: 'Caso no encontrado' });
      }
      return res.json({
        success: true,
        fuente: 'mongodb',
        data: casoActualizado,
        message: 'Caso actualizado exitosamente',
      });
    }

    const indice = memoria.casos.findIndex((c) => c.id === req.params.id);
    if (indice === -1) {
      return res.status(404).json({ success: false, error: 'Caso no encontrado' });
    }
    memoria.casos[indice] = { ...memoria.casos[indice], ...cambios };

    return res.json({
      success: true,
      fuente: 'memoria',
      data: memoria.casos[indice],
      message: 'Caso actualizado exitosamente',
    });
  } catch (error) {
    return res.status(400).json({ success: false, error: error.message });
  }
};

// ============================================================================
// DELETE /api/casos/:id - Eliminar un caso por ID
// ============================================================================
const eliminarCaso = async (req, res) => {
  try {
    if (usarMongo()) {
      if (!mongoose.Types.ObjectId.isValid(req.params.id)) {
        return res.status(404).json({ success: false, error: 'Caso no encontrado' });
      }
      const casoEliminado = await Caso.findByIdAndDelete(req.params.id);
      if (!casoEliminado) {
        return res.status(404).json({ success: false, error: 'Caso no encontrado' });
      }
      return res.json({
        success: true,
        fuente: 'mongodb',
        data: {},
        message: 'Caso eliminado exitosamente',
      });
    }

    const indice = memoria.casos.findIndex((c) => c.id === req.params.id);
    if (indice === -1) {
      return res.status(404).json({ success: false, error: 'Caso no encontrado' });
    }
    memoria.casos.splice(indice, 1);

    return res.json({
      success: true,
      fuente: 'memoria',
      data: {},
      message: 'Caso eliminado exitosamente',
    });
  } catch (error) {
    return res.status(500).json({ success: false, error: error.message });
  }
};

module.exports = {
  obtenerCasos,
  obtenerCaso,
  crearCaso,
  actualizarCaso,
  eliminarCaso,
};
