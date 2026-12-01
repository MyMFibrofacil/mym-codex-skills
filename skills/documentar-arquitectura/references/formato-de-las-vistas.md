# Formato de las cinco vistas

## 00-LEEME.md · Índice y alcance

Identificá el sistema y el límite de lo documentado. Enlazá las cuatro vistas con rutas relativas y ordenalas según el uso, con el gráfico funcional simple como entrada para lectores no técnicos. Definí la raíz de las rutas de código y la convención de las flechas. Enlazá las instrucciones permanentes o planes vigentes cuando existan en el proyecto.

## 01-vista-general.md · Componentes y responsabilidades

Usá un `flowchart` Mermaid y una explicación breve. Mostrá cómo se inicia el sistema y cómo se conectan sus componentes principales. Agrupá por las capas o fronteras que existan en el código. Identificá la interfaz, los procesos principales, el estado y las integraciones cuando correspondan. Si incluís pruebas o empaquetado, marcá su relación con el sistema y si intervienen durante la ejecución.

## 02-flujos-funcionales.md · Operaciones de punta a punta

Usá una sección por operación. Elegí `sequenceDiagram` para intercambios en orden temporal y `flowchart` para recorridos centrados en decisiones. Mostrá quién o qué inicia la operación, los componentes que intervienen y el resultado. Incluí validaciones, guardado y rutas de error o recuperación cuando afecten lo que ocurre. En una integración opcional, indicá qué la activa y cuándo interviene.

## 03-dependencias-archivos.md · Mapa técnico

Mostrá en Mermaid las relaciones internas que ayuden a ubicar un cambio y agregá una tabla breve de módulos y responsabilidades. Usá rutas relativas a la raíz definida en el índice. Si el diagrama agrupa archivos, identificá el conjunto y explicá su alcance. Rotulá las relaciones cuyo tipo importe, como llamadas, HTTP, eventos o persistencia. En proyectos grandes, dividí el mapa por fronteras y conservá los enlaces entre ellas.

Declarar los nodos con etiquetas claras permite detectar identificadores accidentales. Comprobá que cada nodo sea reconocible, que no se representen dos veces los mismos archivos con identificadores distintos y que un módulo separado represente una dependencia real. Los nombres de archivos con espacios o signos pueden ir en etiquetas Mermaid entre comillas, por ejemplo `ENTRADA["Programa/App principal.py"]`.

## 04-grafico-funcional-simple.md · Recorrido para cualquier persona

Usá un único `flowchart` que se pueda leer de principio a fin. Describí las acciones con las palabras que ve o usa la persona. Mostrá las decisiones, los resultados, los errores visibles y las opciones que afecten el recorrido principal. Si el sistema se ejecuta automáticamente, comenzá con lo que lo dispara y terminá con lo que entrega o registra. Reservá el detalle de archivos y protocolos para las vistas técnicas.

## Actualizar un paquete existente

Revisá el índice si cambian el alcance o la navegación. Un cambio de componentes o límites puede afectar la vista general. Un cambio de orden, validación o resultado puede afectar los flujos. Un movimiento de archivos o un cambio de interfaces puede afectar el mapa técnico. Revisá el gráfico simple cuando cambie el recorrido visible o la salida del sistema. Como un mismo cambio puede tocar varias vistas, verificá que todas describan el mismo comportamiento.
