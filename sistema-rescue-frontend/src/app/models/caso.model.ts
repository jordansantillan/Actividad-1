export type Categoria = 'perros' | 'gatos' | 'fauna-silvestre';
export type NivelUrgencia = 'alta' | 'media' | 'baja';
export type EstadoCaso = 'pendiente' | 'en-atencion' | 'resuelto' | 'cerrado';

/** Documento devuelto por la API (MongoDB usa _id; el fallback en memoria usa id). */
export interface Caso {
  _id?: string;
  id?: string;
  titulo: string;
  categoria: Categoria;
  descripcion: string;
  ubicacion: string;
  nivel_urgencia: NivelUrgencia;
  estado: EstadoCaso;
  fecha_registro?: string;
  fecha_actualizacion?: string;
}

export interface CasoPayload {
  titulo: string;
  categoria: Categoria;
  descripcion: string;
  ubicacion: string;
  nivel_urgencia: NivelUrgencia;
  estado?: EstadoCaso;
}

export interface RespuestaApi<T> {
  success: boolean;
  fuente?: string;
  count?: number;
  data: T;
  message?: string;
  error?: string;
  errors?: Array<{ msg?: string; path?: string; param?: string }>;
}

export interface SaludApi {
  success: boolean;
  message: string;
  timestamp: string;
  baseDatos: string;
}

/** Devuelve el identificador válido sin importar el origen (MongoDB o memoria). */
export function idDeCaso(caso: Caso): string {
  return caso._id ?? caso.id ?? '';
}

/** Código corto y legible para mostrar en la tabla. */
export function codigoCaso(caso: Caso): string {
  const id = idDeCaso(caso);
  if (!id) return '—';
  return id.startsWith('R-') ? id : `#${id.slice(-6).toUpperCase()}`;
}
