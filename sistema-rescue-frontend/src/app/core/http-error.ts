import { HttpErrorResponse } from '@angular/common/http';

/** Traduce la respuesta de error del backend a un mensaje legible para el usuario. */
export function extraerMensajeError(error: unknown): string {
  if (error instanceof HttpErrorResponse) {
    if (error.status === 0) {
      return 'No se pudo conectar con la API REST. Verifica que el backend esté encendido y disponible.';
    }

    const cuerpo: unknown = error.error;

    if (cuerpo && typeof cuerpo === 'object') {
      const datos = cuerpo as {
        error?: unknown;
        message?: unknown;
        errors?: Array<{ msg?: unknown }>;
      };

      if (Array.isArray(datos.errors) && datos.errors.length > 0) {
        const mensajes = datos.errors
          .map((item) => (typeof item.msg === 'string' ? item.msg : ''))
          .filter((texto) => texto.length > 0);
        if (mensajes.length > 0) return mensajes.join(' · ');
      }

      if (typeof datos.error === 'string' && datos.error.length > 0) return datos.error;
      if (typeof datos.message === 'string' && datos.message.length > 0) return datos.message;
    }

    if (typeof cuerpo === 'string' && cuerpo.length > 0 && cuerpo.length < 300) return cuerpo;

    return `Error ${error.status}: ${error.statusText || 'la petición fue rechazada'}`;
  }

  return 'Ocurrió un error inesperado al comunicarse con la API.';
}
