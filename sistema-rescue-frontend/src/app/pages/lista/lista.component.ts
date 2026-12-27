import { Component, OnInit, computed, inject, signal } from '@angular/core';
import { ActivatedRoute, RouterLink } from '@angular/router';

import { extraerMensajeError } from '../../core/http-error';
import {
  CATEGORIA_LABEL,
  ESTADO_BADGE,
  ESTADO_LABEL,
  URGENCIA_BADGE,
  URGENCIA_LABEL,
  formatearFecha,
} from '../../models/caso-ui';
import { Caso, codigoCaso, idDeCaso } from '../../models/caso.model';
import { CasosService } from '../../services/casos.service';

@Component({
  selector: 'app-lista',
  imports: [RouterLink],
  templateUrl: './lista.component.html',
})
export class ListaComponent implements OnInit {
  private readonly casosService = inject(CasosService);
  private readonly route = inject(ActivatedRoute);

  readonly casos = signal<Caso[]>([]);
  readonly cargando = signal(true);
  readonly error = signal<string | null>(null);
  readonly mensaje = signal<string | null>(null);
  readonly eliminandoId = signal<string | null>(null);

  readonly busqueda = signal('');
  readonly filtroUrgencia = signal('');
  readonly filtroEstado = signal('');
  readonly filtroCategoria = signal('');

  readonly filtrados = computed(() => {
    const texto = this.busqueda().trim().toLowerCase();
    const urgencia = this.filtroUrgencia();
    const estado = this.filtroEstado();
    const categoria = this.filtroCategoria();

    return this.casos().filter((caso) => {
      if (urgencia && caso.nivel_urgencia !== urgencia) return false;
      if (estado && caso.estado !== estado) return false;
      if (categoria && caso.categoria !== categoria) return false;
      if (!texto) return true;

      const contenido = [
        caso.titulo,
        caso.descripcion,
        caso.ubicacion,
        CATEGORIA_LABEL[caso.categoria],
        codigoCaso(caso),
      ]
        .join(' ')
        .toLowerCase();

      return contenido.includes(texto);
    });
  });

  // Referencias expuestas al template
  readonly idDeCaso = idDeCaso;
  readonly codigoCaso = codigoCaso;
  readonly formatearFecha = formatearFecha;
  readonly categoriaLabel = CATEGORIA_LABEL;
  readonly urgenciaLabel = URGENCIA_LABEL;
  readonly urgenciaBadge = URGENCIA_BADGE;
  readonly estadoLabel = ESTADO_LABEL;
  readonly estadoBadge = ESTADO_BADGE;

  ngOnInit(): void {
    const params = this.route.snapshot.queryParamMap;
    const creado = params.get('creado');
    const editado = params.get('editado');

    if (creado) {
      this.mensaje.set(`Caso "${creado}" registrado correctamente en la API.`);
    } else if (editado) {
      this.mensaje.set(`Caso "${editado}" actualizado correctamente.`);
    }

    this.cargar();
  }

  cargar(): void {
    this.cargando.set(true);
    this.error.set(null);

    this.casosService.obtenerCasos().subscribe({
      next: (respuesta) => {
        this.casos.set(respuesta.data ?? []);
        this.cargando.set(false);
      },
      error: (error: unknown) => {
        this.error.set(extraerMensajeError(error));
        this.cargando.set(false);
      },
    });
  }

  eliminar(caso: Caso): void {
    const id = idDeCaso(caso);
    if (!id) return;

    const confirmado = window.confirm(
      `¿Eliminar el caso "${caso.titulo}"? Esta acción no se puede deshacer.`,
    );
    if (!confirmado) return;

    this.eliminandoId.set(id);
    this.error.set(null);
    this.mensaje.set(null);

    this.casosService.eliminarCaso(id).subscribe({
      next: () => {
        this.casos.update((lista) => lista.filter((item) => idDeCaso(item) !== id));
        this.eliminandoId.set(null);
        this.mensaje.set(`Caso "${caso.titulo}" eliminado correctamente.`);
      },
      error: (error: unknown) => {
        this.error.set(extraerMensajeError(error));
        this.eliminandoId.set(null);
      },
    });
  }

  limpiarFiltros(): void {
    this.busqueda.set('');
    this.filtroUrgencia.set('');
    this.filtroEstado.set('');
    this.filtroCategoria.set('');
  }
}
