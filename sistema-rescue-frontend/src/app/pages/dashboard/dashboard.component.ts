import { Component, OnInit, computed, inject, signal } from '@angular/core';
import { RouterLink } from '@angular/router';
import { catchError, forkJoin, of } from 'rxjs';

import { extraerMensajeError } from '../../core/http-error';
import {
  CATEGORIA_ICONO,
  CATEGORIA_LABEL,
  CATEGORIA_MEDIA,
  ESTADO_BADGE,
  ESTADO_LABEL,
  URGENCIA_BADGE,
  URGENCIA_LABEL,
  formatearFecha,
  formatearFechaHora,
} from '../../models/caso-ui';
import { Caso, SaludApi, idDeCaso } from '../../models/caso.model';
import { CasosService } from '../../services/casos.service';

@Component({
  selector: 'app-dashboard',
  imports: [RouterLink],
  templateUrl: './dashboard.component.html',
})
export class DashboardComponent implements OnInit {
  private readonly casosService = inject(CasosService);

  readonly salud = signal<SaludApi | null>(null);
  readonly casos = signal<Caso[]>([]);
  readonly cargando = signal(true);
  readonly error = signal<string | null>(null);

  readonly total = computed(() => this.casos().length);
  readonly pendientes = computed(
    () => this.casos().filter((caso) => caso.estado === 'pendiente').length,
  );
  readonly enAtencion = computed(
    () => this.casos().filter((caso) => caso.estado === 'en-atencion').length,
  );
  readonly resueltos = computed(
    () =>
      this.casos().filter((caso) => caso.estado === 'resuelto' || caso.estado === 'cerrado')
        .length,
  );
  readonly urgentes = computed(
    () =>
      this.casos().filter(
        (caso) =>
          caso.nivel_urgencia === 'alta' &&
          caso.estado !== 'resuelto' &&
          caso.estado !== 'cerrado',
      ).length,
  );
  readonly recientes = computed(() => this.casos().slice(0, 3));

  // Referencias expuestas al template
  readonly idDeCaso = idDeCaso;
  readonly formatearFecha = formatearFecha;
  readonly formatearFechaHora = formatearFechaHora;
  readonly categoriaLabel = CATEGORIA_LABEL;
  readonly categoriaIcono = CATEGORIA_ICONO;
  readonly categoriaMedia = CATEGORIA_MEDIA;
  readonly urgenciaLabel = URGENCIA_LABEL;
  readonly urgenciaBadge = URGENCIA_BADGE;
  readonly estadoLabel = ESTADO_LABEL;
  readonly estadoBadge = ESTADO_BADGE;

  ngOnInit(): void {
    this.cargar();
  }

  cargar(): void {
    this.cargando.set(true);
    this.error.set(null);

    forkJoin({
      salud: this.casosService.obtenerSalud().pipe(catchError(() => of(null))),
      respuesta: this.casosService.obtenerCasos(),
    }).subscribe({
      next: ({ salud, respuesta }) => {
        this.salud.set(salud);
        this.casos.set(respuesta.data ?? []);
        this.cargando.set(false);
      },
      error: (error: unknown) => {
        this.error.set(extraerMensajeError(error));
        this.cargando.set(false);
      },
    });
  }
}
