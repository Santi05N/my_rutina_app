self.addEventListener("install", () => {
  self.skipWaiting();
});
self.addEventListener("fetch", () => {
  // Deja pasar las peticiones normalmente; evita cachear respuestas dinámicas de estado/WebSockets
});