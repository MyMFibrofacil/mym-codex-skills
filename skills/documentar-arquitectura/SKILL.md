---
name: documentar-arquitectura
description: Genera, revisa o actualiza cinco vistas de la arquitectura de un proyecto en Markdown y Mermaid. Usala para documentar una base de código, explicar sus flujos y dependencias o mantener sus diagramas de arquitectura después de un cambio.
---

# Documentar arquitectura

1. Leé el `AGENTS.md` aplicable, la documentación existente y, si el pedido trata sobre cambios recientes, el diff pertinente. Delimitá la raíz, las aplicaciones, las ediciones y los componentes que abarca el pedido. Si hay código anterior y nuevo durante una migración, identificá qué punto de entrada usa cada uno.
2. Revisá los puntos de entrada, configuración, pantallas o comandos, rutas, servicios, modelos, persistencia e integraciones que correspondan. Seguí el registro de rutas y las llamadas o eventos hasta sus efectos. Usá pruebas y configuración para corroborar condiciones y errores. Indicá las inferencias y cualquier comportamiento que requiera una prueba en ejecución para confirmarse.
3. Leé [el formato de las cinco vistas](references/formato-de-las-vistas.md). Para generar el paquete, creá los cinco Markdown en `docs/arquitectura/`, salvo que el proyecto o el usuario indique otra ubicación. Para actualizarlo, editá las vistas que afecte el cambio y revisá el índice si se altera el alcance o la navegación. Para una revisión, presentá los hallazgos y aplicá cambios según el pedido.
4. Comprobá que los enlaces relativos resuelvan y que las rutas y nombres técnicos correspondan al proyecto. Verificá el sentido y el tipo de las flechas, la consistencia entre vistas y la definición única de los nodos de cada gráfico. Usá el renderizador Mermaid del proyecto si está disponible. Si la revisión es estática, informalo en la entrega y mencioná las ramas funcionales o integraciones que requieran verificación adicional.

En documentación de arquitectura existente, conservá las reglas de mantenimiento del proyecto y las decisiones vigentes. Usá nombres de configuración o tipos de datos cuando sean relevantes y omití credenciales y valores privados. Entregá las rutas de las vistas creadas o actualizadas y los hallazgos relevantes.
