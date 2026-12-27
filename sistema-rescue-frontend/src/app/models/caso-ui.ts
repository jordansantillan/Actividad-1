import { Categoria, EstadoCaso, NivelUrgencia } from './caso.model';

export const CATEGORIA_LABEL: Record<Categoria, string> = {
  perros: 'Perros',
  gatos: 'Gatos',
  'fauna-silvestre': 'Fauna silvestre',
};

export const CATEGORIA_ICONO: Record<Categoria, string> = {
  perros: '🐕',
  gatos: '🐈',
  'fauna-silvestre': '🦜',
};

export const CATEGORIA_MEDIA: Record<Categoria, string> = {
  perros: '',
  gatos: 'card__media--cat',
  'fauna-silvestre': 'card__media--bird',
};

export const URGENCIA_LABEL: Record<NivelUrgencia, string> = {
  alta: 'Alta',
  media: 'Media',
  baja: 'Baja',
};

export const URGENCIA_BADGE: Record<NivelUrgencia, string> = {
  alta: 'badge--alta',
  media: 'badge--media',
  baja: 'badge--baja',
};

export const ESTADO_LABEL: Record<EstadoCaso, string> = {
  pendiente: 'Pendiente',
  'en-atencion': 'En atención',
  resuelto: 'Resuelto',
  cerrado: 'Cerrado',
};

export const ESTADO_BADGE: Record<EstadoCaso, string> = {
  pendiente: 'badge--warning',
  'en-atencion': 'badge--info',
  resuelto: 'badge--success',
  cerrado: 'badge--neutral',
};

export function formatearFecha(valor?: string | Date | null): string {
  if (!valor) return '—';
  const fecha = valor instanceof Date ? valor : new Date(valor);
  if (Number.isNaN(fecha.getTime())) return '—';
  return fecha.toLocaleDateString('es-EC', {
    day: '2-digit',
    month: '2-digit',
    year: 'numeric',
  });
}

export function formatearFechaHora(valor?: string | Date | null): string {
  if (!valor) return '—';
  const fecha = valor instanceof Date ? valor : new Date(valor);
  if (Number.isNaN(fecha.getTime())) return '—';
  return fecha.toLocaleString('es-EC', {
    day: '2-digit',
    month: '2-digit',
    year: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
    second: '2-digit',
  });
}
