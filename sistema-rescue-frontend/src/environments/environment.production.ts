// Entorno de producción.
// En Vercel el archivo vercel.json reenvía /api hacia el backend público de Render,
// por eso la SPA usa una ruta relativa. Si prefieres consumir la API directamente,
// cambia apiUrl por la URL pública del backend (por ejemplo https://mi-backend.onrender.com/api).
export const environment = {
  production: true,
  apiUrl: '/api',
};
