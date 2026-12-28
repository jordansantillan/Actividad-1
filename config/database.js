/**
 * Configuración de la base de datos (MongoDB / Mongoose)
 * Sistema de Control de Rescate - Actividad 8
 *
 * Variables de entorno:
 *   MONGODB_URI -> cadena de conexión a MongoDB
 *                  (por defecto: mongodb://localhost:27017/sistema-rescate)
 */
const mongoose = require('mongoose');

const MONGODB_URI =
  process.env.MONGODB_URI || 'mongodb://localhost:27017/sistema-rescate';

/**
 * Oculta la contraseña de la cadena de conexión antes de mostrarla en los logs.
 * Ejemplo: mongodb+srv://usuario:********@cluster.mongodb.net/bd
 * @param {string} uri
 * @returns {string}
 */
function ocultarCredenciales(uri) {
  return uri.replace(/\/\/([^:@/]+):([^@/]+)@/, '//$1:********@');
}

/**
 * Intenta conectar con MongoDB.
 * Si no hay un servidor MongoDB disponible, la API continúa funcionando
 * con el almacenamiento en memoria de los controladores (fallback).
 * @returns {Promise<boolean>} true si la conexión fue exitosa
 */
async function conectarDB() {
  try {
    await mongoose.connect(MONGODB_URI, {
      serverSelectionTimeoutMS: 2000,
    });
    console.log('Conectado a MongoDB:', ocultarCredenciales(MONGODB_URI));
    return true;
  } catch (error) {
    console.warn('No se pudo conectar a MongoDB:', error.message);
    console.warn('Se usará almacenamiento en memoria como respaldo.');
    return false;
  }
}

/**
 * Indica si la conexión con MongoDB está activa.
 * @returns {boolean}
 */
function estaConectada() {
  return mongoose.connection.readyState === 1;
}

module.exports = { conectarDB, estaConectada, MONGODB_URI };
