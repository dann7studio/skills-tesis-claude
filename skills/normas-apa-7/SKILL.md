---
name: normas-apa-7
description: Aplica, corrige y verifica las normas APA 7.ª edición en español (citas en el texto, lista de referencias, formato de documento, tablas y figuras). Úsala siempre que el usuario mencione APA, "normas APA", "séptima edición", citar, referenciar, bibliografía, lista de referencias, "poner en APA", revisar o corregir citas, formato de tesis, ensayo, artículo, informe o trabajo académico, aunque no diga explícitamente "APA 7". También cuando pida convertir referencias de otro estilo (APA 6, Vancouver, ICONTEC) a APA 7 o citar fuentes como páginas web, leyes, tesis, informes, redes sociales o herramientas de IA.
---

# Normas APA 7.ª edición

Esta skill sirve para que el texto académico del usuario cumpla APA 7 de forma precisa y consistente. Los errores más comunes (mayúsculas en títulos, cursivas mal puestas, DOI con formato viejo, "et al." mal usado, citas que no coinciden con la lista) son detalles pequeños pero los evaluadores y revisores los detectan de inmediato, así que la meta es exactitud, no aproximación.

## Flujo de trabajo

1. **Identificar la tarea**: ¿redactar citas nuevas, corregir un texto ya escrito, construir/convertir una lista de referencias, o dar formato a un documento?
2. **Leer la referencia que corresponda** (solo la necesaria):
   - Citas en el texto, citas textuales, fuentes secundarias → `references/citas-en-texto.md`
   - Entradas de la lista de referencias por tipo de fuente (libro, artículo, web, tesis, ley, IA, etc.) → `references/lista-de-referencias.md`
   - Márgenes, fuente, interlineado, niveles de título, tablas, figuras, números, abreviaturas → `references/formato-documento.md`
3. **Trabajar sobre los datos reales** que dé el usuario. Si falta un dato imprescindible (año, editorial, volumen, DOI, URL), pedirlo o dejarlo marcado como `[FALTA: …]`. Nunca inventar DOI, páginas, años ni autores: una referencia inventada es peor que una incompleta, porque en trabajos académicos puede considerarse fabricación de fuentes.
4. **Entregar** el resultado y una nota breve de qué se corrigió y por qué (ver "Formato de respuesta").
5. **Verificar coherencia cruzada** antes de cerrar (ver "Lista de verificación final").

## Decisiones que conviene confirmar una sola vez

Preguntar solo si no se infiere del contexto, y recordar la respuesta durante la conversación:

- **Conector "y" vs "&"**: APA 7 en inglés usa "&" entre paréntesis y en la lista; en documentos en español lo habitual es "y" en todas partes, y los archivos de referencia de esta skill usan "y". Si el usuario no indica nada, usar "y" y avisarlo en una línea; si su institución pide "&", cambiarlo en citas y lista. Lo esencial es no mezclar.
- **Si la institución tiene una guía propia** (por ejemplo universidades que adaptan APA), prevalece su guía en los puntos donde difiera; señalar la diferencia en vez de callarla.
- **Idioma de las fuentes**: las abreviaturas del texto (s. f., pp., Ed., 2.ª ed.) siguen el idioma del documento, no el de la fuente.

## Principios que evitan la mayoría de errores

- **Cada cita en el texto tiene su entrada en la lista, y viceversa.** Excepción: comunicaciones personales (entrevistas no publicadas, correos, mensajes) se citan solo en el texto.
- **Autor-fecha**: la cita en el texto lleva apellido(s) y año; las páginas solo en citas textuales (o cuando se quiera orientar al lector a un pasaje concreto).
- **Sin datos obsoletos**: APA 7 no usa lugar de publicación, no usa "Recuperado de", no usa "doi:" ni "DOI:" antes del enlace, y no pone fecha de consulta salvo que el contenido cambie con el tiempo (wikis, perfiles, páginas sin archivar).
- **Mayúsculas**: títulos de libros, artículos, capítulos, informes y páginas web van en minúscula (solo mayúscula inicial y nombres propios); el nombre de la revista se escribe tal como la propia revista lo escribe. Ver detalle en la referencia.
- **Cursiva**: título de obras independientes (libro, informe, tesis, página web) y nombre de revista + volumen. No se cursivan los títulos de artículos ni de capítulos.
- **Hasta 20 autores** se listan todos; con 21 o más: primeros 19, puntos suspensivos y el último.
- **Dos o más fuentes del mismo autor y año**: se diferencian con letras (2020a, 2020b) ordenadas alfabéticamente por título en la lista.

## Formato de respuesta

Adaptar al pedido, pero por defecto:

- **Si el usuario pide referencias corregidas o nuevas**: entregar primero la lista final lista para copiar (orden alfabético, sangría francesa descrita si se entrega en texto plano), y debajo una tabla breve de "qué cambié" con la regla aplicada.
- **Si pide revisar un texto con citas**: señalar cada problema con la cita original, la cita corregida y una frase de motivo. Agrupar los errores repetidos para no saturar.
- **Si el usuario adjunta un .docx**: aplicar los cambios en el mismo archivo usando la skill de docx, conservando el resto del contenido, y devolver el archivo. Cursivas y sangría francesa deben quedar aplicadas realmente, no descritas.
- **Si faltan datos**: listar al final qué datos faltan por referencia, para que el usuario los complete.
- Responder en español, con tono directo; no explicar toda la norma si el usuario solo pidió corregir tres referencias.

## Lista de verificación final

Repasar mentalmente antes de entregar:

1. ¿Todas las citas del texto aparecen en la lista y todas las de la lista se citan en el texto?
2. ¿Los apellidos y años coinciden exactamente entre cita y entrada?
3. ¿Orden alfabético correcto (por apellido, letra a letra; sin autor, por título)?
4. ¿Cursivas, mayúsculas y puntuación según el tipo de fuente?
5. ¿DOI/URL en formato `https://doi.org/...` y sin punto final después del enlace?
6. ¿"et al." usado desde la primera cita cuando hay tres o más autores?
7. ¿Citas textuales con página y, si pasan de 40 palabras, en bloque sin comillas?
8. ¿Coherencia en el conector "y"/"&" y en el uso de "(s. f.)"?
