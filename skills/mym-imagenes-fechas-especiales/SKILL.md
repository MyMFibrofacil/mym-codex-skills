---
name: mym-imagenes-fechas-especiales
description: Crea y guarda publicaciones de feed de Instagram para feriados, efemérides, fechas estacionales y avisos visuales de MyM Fibrofacil, con textos operativos proporcionados por Pablo. Excluye Stories (historias) y promociones de productos.
---

# Imágenes de fechas especiales — MyM Fibrofacil

Crear una pieza visual para el feed de Instagram por cada fecha del calendario mensual indicado. La imagen puede contener el nombre de la fecha y datos operativos exactos que Pablo haya proporcionado. Si el pedido combina feed e historias, aplicar esta skill solo a las piezas de feed. Esta skill crea imágenes; no redacta copys para captions, WhatsApp ni correo.

## Formato y archivo compartido de Canva

- Usar siempre 1080 × 1350 px (vertical 4:5) para cada página de feed y cada imagen final. Si la herramienta genera el arte en otra resolución, ajustar el encuadre a 4:5 y redimensionar a 1080 × 1350 antes de añadir textos y marca.
- Abrir por ID el diseño existente [«Post Instagram»](https://www.canva.com/design/DAHcCIZ5mzU/edit), `DAHcCIZ5mzU`. Es el único archivo de Canva para productos y fechas especiales. Agregar una página en blanco al final por cada pieza nueva y componer o incorporar allí el arte de la ocasión. En correcciones, editar la página de esa pieza.
- Conservar la página base de Cocina Pocket y las demás páginas existentes. Nunca crear otro diseño de Canva, duplicar el archivo completo ni cambiar su tamaño. Si no se puede editar el diseño existente o agregar páginas en él, informar el bloqueo y conservar el mismo archivo como destino.

## Fuente y selección de fechas

- Leer el JSON indicado por Pablo. Si no indica un mes, buscarlo en `G:\\Mi unidad\\mym redes\\Planificación\\<Mes AAAA>\\fechas_importantes.json` y elegir el archivo del mes solicitado.
- Confirmar que el JSON se pueda leer, que `mes` coincida con el archivo solicitado y que cada fecha pertenezca a ese mes. No editar el calendario.
- Crear una imagen para cada entrada de `fechas`, incluso si `relevancia_mym` es `baja` o `ninguna`, salvo que Pablo pida filtrar fechas.
- Tratar `nombre`, `tipo`, `alcance` y `observaciones` como contexto para representar la ocasión. No presentar una efeméride como feriado.
- Para fechas sensibles, usar un tratamiento respetuoso, no comercial y acorde a las observaciones.

## Texto y datos operativos

- Se permite texto dentro de la imagen. Usar el nombre de la ocasión, la fecha y cualquier mensaje operativo que Pablo haya indicado para esa fecha.
- No inferir si MyM abre o cierra por ser feriado o día no laborable. Tampoco inferir horarios por calendario, costumbre ni observaciones.
- Mantener literalmente los datos de atención proporcionados. No añadir horarios, asuetos, promociones, precios, llamados a la acción ni slogans no solicitados.
- Si el estado de atención es relevante pero no fue informado, crear la imagen de la ocasión sin afirmar si se trabaja. No bloquear el resto del lote; dejar constancia de ese dato faltante al entregar.
- Antes de generar, cruzar los horarios comunicados en el pedido actual con la referencia [operativa-diciembre-2026.json](references/operativa-diciembre-2026.json) cuando el mes sea `2026-12`. Si hay discrepancia, prevalece la instrucción más reciente de Pablo.
- No redactar ni adjuntar el copy de la publicación. El texto dentro del arte se limita a la ocasión y a la información específica confirmada.

## Dirección visual

- Antes de diseñar, consultar [estilos-aprobados.md](references/estilos-aprobados.md) y aplicar las preferencias generales y los estilos aprobados que correspondan a la ocasión. La guía inicia vacía: no asumir preferencias hasta que Pablo las confirme.
- Durante las correcciones, aplicar cada pedido a la pieza actual. Al quedar aprobada, registrar en la guía las preferencias que Pablo identifique como generales. Si un criterio se repite en distintas piezas sin que Pablo lo haya declarado general, anotarlo como tendencia por confirmar; no convertirlo en regla hasta que Pablo lo confirme. No registrar como aprobado un borrador rechazado o sin aprobación.
- Mantener en la guía un registro breve y práctico de estilos aprobados, preferencias recurrentes, cosas a evitar y referencias a imágenes finales aprobadas. Anotar el tipo de ocasión y el criterio visual útil; enlazar el archivo final existente en vez de duplicarlo. Si una indicación nueva contradice una preferencia guardada, seguir la indicación nueva para el pedido actual y actualizar la preferencia cuando Pablo indique que el cambio es general.
- Diseñar cada ocasión con una imagen original adecuada a su tema y a MyM, en una página propia del diseño compartido. Reservar la composición de Cocina Pocket para las piezas de producto.
- No agregar productos de MyM salvo que Pablo pida expresamente incluir uno y haya una foto real de referencia disponible entre los archivos provistos o recursos del proyecto.
- Si Pablo pide incluir un producto en una pieza de fecha especial, identificarlo por código y consultar en la pestaña «Hoja 1» de la planilla de productos las medidas `alto_cm`, `ancho_cm` y `profundidad_cm`. Usar las dimensiones disponibles para que el producto tenga una escala razonable frente a la ambientación; no inferir medidas faltantes.
- Para integrar el producto con la escena, preparar o generar la ambientación por separado y componer encima el recorte de la foto real. Mantener la proporción, forma, piezas, color y acabado del producto; no pedir al generador que lo redibuje ni estirarlo o alterarlo. Ajustar perspectiva, iluminación y sombra para integrarlo sin ocultar detalles.
- Si no se encuentran medidas, la foto no permite un recorte fiel o no se puede representar la escala con fiabilidad, no simular precisión dimensional: usar una composición neutra que no sugiera una escala engañosa o explicar qué referencia hace falta. Las medidas guían la composición y no se agregan como texto salvo que Pablo lo solicite.
- Hacer que el tratamiento visual corresponda tanto a la ocasión como al mes. Antes de crear el lote, identificar si el mes tiene una temática estacional o cultural pertinente en el país indicado. Cuando exista, mantenerla de forma coherente en todas las piezas del mes, variando las escenas para que no parezcan duplicadas; no imponerla si no corresponde.
- Para campañas de diciembre en Argentina, dar a todo el lote una ambientación navideña o de fiestas, aunque la fecha individual no sea una celebración navideña.
- En Argentina, considerar el 8 de diciembre como la tradición familiar de armar el arbolito de Navidad con los chicos. Si Pablo pide incluir la Escalera Niño, buscar y usar una foto real del modelo como referencia, mantener forma, colores y detalles, y representar un uso estable con supervisión adulta; no inventar un modelo ni afirmar características no documentadas.
- Para el 31 de diciembre en Argentina, identificar la ocasión como «31 de diciembre» y evitar «Nochevieja». Si el objetivo es el saludo de fin de año, hacer que «Felices Fiestas» sea el mensaje principal y dejar el horario confirmado en un nivel secundario.
- Para Navidad, priorizar el saludo «Felices Fiestas» cuando así lo indique Pablo. Si Pablo confirma que la fábrica cierra, comunicarlo como leyenda secundaria; nunca deducir el cierre solo porque sea feriado.
- Tratar tradiciones estacionales y jerarquía de mensajes como criterios reutilizables; no reutilizar horarios ni estados de atención de un año anterior. Confirmar esos datos para cada año.
- Todas las imágenes finales deben incluir el logo oficial de MyM y el texto exacto «MyM Fibrofacil». La skill incluye una copia fiel de `G:\\Mi unidad\\mym redes\\data\\logo.png` en [logo.png](assets/logo.png); preservar su diseño y proporciones, quitando el fondo blanco al componerlo. Se permite tintar el trazo con un tono integrado a la foto para que parezca impreso. No usar placa, etiqueta ni recuadro blanco.
- La marca es obligatoria incluso cuando la imagen ya esté aprobada. Si hay que añadirla a un arte existente, superponer el logo y el nombre como una capa final determinista, sin regenerar, recortar ni retocar la imagen base. Usar `scripts/overlay_brand_lockup.py` cuando el formato sea compatible; conservar un archivo anterior si existe y guardar una nueva versión.
- Mantener una apariencia cuidada y coherente entre el lote, con variaciones visuales apropiadas a cada fecha. No forzar la misma escena para todas.
- Para texto factual (en especial horarios), comprobar que esté escrito exactamente, que se lea bien en teléfono y no esté cortado. Si la generación rasteriza mal el texto, corregirlo con una herramienta de composición disponible antes de entregar; nunca dar por válido un horario ilegible o alterado.

## Marca en piezas finales

- Antes de entregar, comprobar que cada archivo final contiene el logo oficial y «MyM Fibrofacil» con contraste y tamaño legibles. No entregar piezas sin marca.
- Al adaptar una pieza aprobada, conservar intactos todos los píxeles fuera del área de la firma visual añadida.

## Guardado y entrega

Confirmar que cada pieza quedó guardada en su página en el diseño compartido y que la página y la imagen exportada miden 1080 × 1350 px. Guardar cada imagen exportada en la carpeta `Instagram` del mes correspondiente, en `G:\\Mi unidad\\mym redes\\Planificación\\<Mes AAAA>\\Instagram\\`.

- Usar el nombre del mes en español y el año, por ejemplo `Diciembre 2026`.
- Crear `Instagram` si no existe y reutilizarla si ya está creada.
- Guardar directamente en esa carpeta una imagen o varias por cada fecha, con nombres descriptivos que incluyan la fecha ISO y el nombre de la ocasión, por ejemplo `2026-12-24_nochebuena_instagram.png`.
- Si ya existe un archivo con ese nombre, no sobrescribirlo: crear una versión numerada.
- Guardar solo archivos finales listos para publicar, no borradores ni imágenes intermedias.
- Inspeccionar cada imagen final y confirmar visualmente contenido, ortografía, encuadre, legibilidad y texto operativo.
- Al entregar, informar las fechas procesadas, el enlace al diseño con las páginas correspondientes, las rutas reales de las imágenes y cualquier fecha cuyo horario de MyM no haya sido proporcionado. No publicar ni programar las piezas.

## Lote de diciembre de 2026

Al procesar diciembre de 2026, generar una imagen por cada fecha que esté presente en ese momento en el JSON. La referencia operativa vinculada arriba indica los días con horario confirmado; no asumir que el feriado del 25 implica cierre de MyM.

## Ejemplos de activación

- «Usá el calendario 2026-12 y prepará todas las imágenes para Instagram.»
- «Hacé las imágenes de las fechas importantes de enero y guardalas en sus carpetas.»
- «Prepará una imagen para el feriado del 8 de diciembre con el aviso de que no trabajamos.»





