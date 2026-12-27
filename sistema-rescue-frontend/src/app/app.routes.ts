import { Routes } from '@angular/router';

export const routes: Routes = [
  {
    path: '',
    pathMatch: 'full',
    redirectTo: 'dashboard',
  },
  {
    path: 'dashboard',
    title: 'Inicio - Refugio Huellitas',
    loadComponent: () =>
      import('./pages/dashboard/dashboard.component').then((m) => m.DashboardComponent),
  },
  {
    path: 'reportar',
    title: 'Reportar rescate - Refugio Huellitas',
    loadComponent: () =>
      import('./pages/formulario/formulario.component').then((m) => m.FormularioComponent),
  },
  {
    path: 'editar/:id',
    title: 'Editar caso - Refugio Huellitas',
    loadComponent: () =>
      import('./pages/formulario/formulario.component').then((m) => m.FormularioComponent),
  },
  {
    path: 'rescates',
    title: 'Rescates registrados - Refugio Huellitas',
    loadComponent: () =>
      import('./pages/lista/lista.component').then((m) => m.ListaComponent),
  },
  {
    path: '**',
    redirectTo: 'dashboard',
  },
];
