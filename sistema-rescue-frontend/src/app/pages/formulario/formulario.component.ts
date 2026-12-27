import { Component, OnInit, inject, signal } from '@angular/core';
import { NonNullableFormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { ActivatedRoute, Router, RouterLink } from '@angular/router';

import { extraerMensajeError } from '../../core/http-error';
import {
  CasoPayload,
  Categoria,
  EstadoCaso,
  NivelUrgencia,
} from '../../models/caso.model';
import { CasosService } from '../../services/casos.service';

@Component({
  selector: 'app-formulario',
  imports: [ReactiveFormsModule, RouterLink],
  templateUrl: './formulario.component.html',
})
export class FormularioComponent implements OnInit {
  private readonly fb = inject(NonNullableFormBuilder);
  private readonly casosService = inject(CasosService);
  private readonly route = inject(ActivatedRoute);
  private readonly router = inject(Router);

  readonly modoEdicion = signal(false);
  readonly casoId = signal<string | null>(null);
  readonly enviando = signal(false);
  readonly cargandoEdicion = signal(false);
  readonly errorServidor = signal<string | null>(null);

  readonly form = this.fb.group({
    titulo: ['', [Validators.required, Validators.maxLength(120)]],
    categoria: ['', [Validators.required]],
    ubicacion: ['', [Validators.required]],
    nivel_urgencia: ['', [Validators.required]],
    estado: ['pendiente'],
    descripcion: ['', [Validators.required]],
  });

  ngOnInit(): void {
    const id = this.route.snapshot.paramMap.get('id');
    if (id) {
      this.modoEdicion.set(true);
      this.casoId.set(id);
      this.cargarCaso(id);
    }
  }

  /** Indica si un campo debe mostrarse como inválido en la plantilla. */
  campoInvalido(
    nombre: 'titulo' | 'categoria' | 'ubicacion' | 'nivel_urgencia' | 'descripcion' | 'estado',
  ): boolean {
    const control = this.form.controls[nombre];
    return control.invalid && (control.touched || control.dirty);
  }

  enviar(): void {
    if (this.form.invalid) {
      this.form.markAllAsTouched();
      return;
    }

    const datos = this.form.getRawValue();
    const payload: CasoPayload = {
      titulo: datos.titulo.trim(),
      categoria: datos.categoria as Categoria,
      ubicacion: datos.ubicacion.trim(),
      nivel_urgencia: datos.nivel_urgencia as NivelUrgencia,
      estado: datos.estado as EstadoCaso,
      descripcion: datos.descripcion.trim(),
    };

    this.enviando.set(true);
    this.errorServidor.set(null);

    const id = this.casoId();
    const peticion$ =
      this.modoEdicion() && id
        ? this.casosService.actualizarCaso(id, payload)
        : this.casosService.crearCaso(payload);

    peticion$.subscribe({
      next: (respuesta) => {
        this.enviando.set(false);
        const queryParams = this.modoEdicion()
          ? { editado: respuesta.data.titulo }
          : { creado: respuesta.data.titulo };
        void this.router.navigate(['/rescates'], { queryParams });
      },
      error: (error: unknown) => {
        this.errorServidor.set(extraerMensajeError(error));
        this.enviando.set(false);
      },
    });
  }

  limpiar(): void {
    this.errorServidor.set(null);
    if (this.modoEdicion()) {
      const id = this.casoId();
      if (id) this.cargarCaso(id);
      return;
    }
    this.form.reset({
      titulo: '',
      categoria: '',
      ubicacion: '',
      nivel_urgencia: '',
      estado: 'pendiente',
      descripcion: '',
    });
  }

  private cargarCaso(id: string): void {
    this.cargandoEdicion.set(true);
    this.errorServidor.set(null);

    this.casosService.obtenerCaso(id).subscribe({
      next: (respuesta) => {
        const caso = respuesta.data;
        this.form.patchValue({
          titulo: caso.titulo,
          categoria: caso.categoria,
          ubicacion: caso.ubicacion,
          nivel_urgencia: caso.nivel_urgencia,
          estado: caso.estado,
          descripcion: caso.descripcion,
        });
        this.cargandoEdicion.set(false);
      },
      error: (error: unknown) => {
        this.errorServidor.set(extraerMensajeError(error));
        this.cargandoEdicion.set(false);
      },
    });
  }
}
