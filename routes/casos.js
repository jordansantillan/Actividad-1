const express = require('express');
const Caso = require('../models/Caso');

const router = express.Router();

// GET - Obtener todos los casos
router.get('/', async (req, res) => {
  try {
    const casos = await Caso.find().sort({ fecha_registro: -1 });
    res.json({
      success: true,
      count: casos.length,
      data: casos,
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      error: error.message,
    });
  }
});

// GET - Obtener un caso por ID
router.get('/:id', async (req, res) => {
  try {
    const caso = await Caso.findById(req.params.id);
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
router.post('/', async (req, res) => {
  try {
    const caso = new Caso({
      titulo: req.body.titulo,
      categoria: req.body.categoria,
      descripcion: req.body.descripcion,
      ubicacion: req.body.ubicacion,
      nivel_urgencia: req.body.nivel_urgencia,
      estado: req.body.estado || 'pendiente',
    });

    const nuevoCaso = await caso.save();
    res.status(201).json({
      success: true,
      data: nuevoCaso,
      message: 'Caso creado exitosamente',
    });
  } catch (error) {
    res.status(400).json({
      success: false,
      error: error.message,
    });
  }
});

// PUT - Actualizar un caso por ID
router.put('/:id', async (req, res) => {
  try {
    const casoActualizado = await Caso.findByIdAndUpdate(
      req.params.id,
      {
        titulo: req.body.titulo,
        categoria: req.body.categoria,
        descripcion: req.body.descripcion,
        ubicacion: req.body.ubicacion,
        nivel_urgencia: req.body.nivel_urgencia,
        estado: req.body.estado,
        fecha_actualizacion: Date.now(),
      },
      {
        new: true,
        runValidators: true,
      }
    );

    if (!casoActualizado) {
      return res.status(404).json({
        success: false,
        error: 'Caso no encontrado',
      });
    }

    res.json({
      success: true,
      data: casoActualizado,
      message: 'Caso actualizado exitosamente',
    });
  } catch (error) {
    res.status(400).json({
      success: false,
      error: error.message,
    });
  }
});

// DELETE - Eliminar un caso por ID
router.delete('/:id', async (req, res) => {
  try {
    const casoEliminado = await Caso.findByIdAndDelete(req.params.id);

    if (!casoEliminado) {
      return res.status(404).json({
        success: false,
        error: 'Caso no encontrado',
      });
    }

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

module.exports = router;