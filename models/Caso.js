const mongoose = require('mongoose');

const casoSchema = new mongoose.Schema({
  titulo: {
    type: String,
    required: [true, 'El título es obligatorio'],
    trim: true,
    maxlength: [120, 'El título no puede tener más de 120 caracteres'],
  },
  categoria: {
    type: String,
    required: [true, 'La categoría es obligatoria'],
    enum: ['perros', 'gatos', 'fauna-silvestre'],
    default: 'perros',
  },
  descripcion: {
    type: String,
    required: [true, 'La descripción es obligatoria'],
    trim: true,
  },
  ubicacion: {
    type: String,
    required: [true, 'La ubicación es obligatoria'],
    trim: true,
  },
  nivel_urgencia: {
    type: String,
    required: [true, 'El nivel de urgencia es obligatorio'],
    enum: ['alta', 'media', 'baja'],
    default: 'media',
  },
  estado: {
    type: String,
    enum: ['pendiente', 'en-atencion', 'resuelto', 'cerrado'],
    default: 'pendiente',
  },
  fecha_registro: {
    type: Date,
    default: Date.now,
  },
  fecha_actualizacion: {
    type: Date,
    default: Date.now,
  },
});

// Índices para mejorar queries de búsqueda
casoSchema.index({ titulo: 'text', categoria: 'text' });
casoSchema.index({ nivel_urgencia: 1, estado: 1 });

module.exports = mongoose.model('Caso', casoSchema);