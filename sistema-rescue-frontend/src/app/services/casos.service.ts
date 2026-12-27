import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { environment } from '../../environments/environment';
import { Caso, CasoPayload, RespuestaApi, SaludApi } from '../models/caso.model';

/**
 * Servicio Angular que consume la API REST de la Actividad 8.
 * Todas las peticiones son asíncronas y devuelven Observables de RxJS.
 */
@Injectable({ providedIn: 'root' })
export class CasosService {
  private readonly http = inject(HttpClient);
  private readonly baseUrl = environment.apiUrl;

  /** GET /api/salud */
  obtenerSalud(): Observable<SaludApi> {
    return this.http.get<SaludApi>(`${this.baseUrl}/salud`);
  }

  /** GET /api/casos */
  obtenerCasos(): Observable<RespuestaApi<Caso[]>> {
    return this.http.get<RespuestaApi<Caso[]>>(`${this.baseUrl}/casos`);
  }

  /** GET /api/casos/:id */
  obtenerCaso(id: string): Observable<RespuestaApi<Caso>> {
    return this.http.get<RespuestaApi<Caso>>(`${this.baseUrl}/casos/${encodeURIComponent(id)}`);
  }

  /** POST /api/casos */
  crearCaso(payload: CasoPayload): Observable<RespuestaApi<Caso>> {
    return this.http.post<RespuestaApi<Caso>>(`${this.baseUrl}/casos`, payload);
  }

  /** PUT /api/casos/:id */
  actualizarCaso(id: string, payload: CasoPayload): Observable<RespuestaApi<Caso>> {
    return this.http.put<RespuestaApi<Caso>>(
      `${this.baseUrl}/casos/${encodeURIComponent(id)}`,
      payload,
    );
  }

  /** DELETE /api/casos/:id */
  eliminarCaso(id: string): Observable<RespuestaApi<Record<string, never>>> {
    return this.http.delete<RespuestaApi<Record<string, never>>>(
      `${this.baseUrl}/casos/${encodeURIComponent(id)}`,
    );
  }
}
