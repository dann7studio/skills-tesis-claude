---
name: tesis-referencias
description: Revisa las citas en el texto y la lista de referencias de una tesis o trabajo de grado en español, según las normas APA 7.ª edición (por defecto, el estándar internacional). Úsala cuando el usuario pida revisar citas, referencias, bibliografía o lista de referencias; cuando las citas y las referencias no coincidan (citas sin referencia, referencias sin cita, años o apellidos distintos); cuando pregunte por el formato APA de una referencia, un DOI, una cita textual, et al., s. f. o una cita secundaria; o cuando quiera saber si una fuente es real. No la uses para redactar secciones de la tesis: para eso está redaccion-tesis. Tampoco para el formato general del documento (márgenes, títulos, portada): para eso está tesis-formato. No confirma que una fuente exista.
---

# Citas y referencias

## Paso 1: pide lo que necesitas
1. La norma. Por defecto usa APA 7.ª edición, que es el estándar
   internacional. Si la universidad del usuario exige otro manual, que lo indique:
   aplica sus diferencias con APA 7 y dilo en la respuesta. Si el usuario
   no dice nada, aplica APA 7 y pregúntale al final si su universidad pide
   otro manual.
2. El texto con sus citas (un capítulo o un fragmento).
3. La lista de referencias.
No mezcles normas en una misma lista: se escoge una y se mantiene en
todo el trabajo. Si falta la lista o el texto, revisa lo que
haya y pide lo otro al final. No bloquees la revisión.

## Paso 2: cruce de citas y referencias
Compara en ambos sentidos y entrega una tabla:
- Citas del texto que no tienen referencia.
- Referencias que ninguna cita menciona.
- Diferencias de año entre la cita y la referencia (2019 en una, 2020 en
  la otra).
- Diferencias en la grafía del apellido (Gonzalez y González).
- Autores o cantidad de autores distintos entre cita y referencia.
Excepción: las comunicaciones personales (entrevistas propias, correos,
chats) van solo en el texto. No van en la lista, y no es un error que
falten.

## Paso 3: revisa cada referencia
Aplica la norma elegida. Comprueba:
- Elementos mínimos: autor, fecha, título y fuente. Si falta uno,
  márcalo.
- Orden alfabético por apellido. Misma persona: por año. Sin autor: por
  el título.
- Sangría francesa de 1,27 cm desde la segunda línea.
- Cursivas según el tipo de fuente (libro, revista, tesis, página web).
- DOI o URL completo y sin cortar.
- Tres o más autores: en el texto se usa et al. En APA 7 la lista
  incluye hasta 20 autores; con 21 o más, los 19 primeros, puntos
  suspensivos y el último.
- DOI en formato de enlace: https://doi.org/xxxx (APA 7).
- Artículo: el título va sin cursiva; solo el nombre de la revista y el
  volumen. Libro: sin lugar de publicación, solo la editorial.
- APA 7: lista a doble espacio, con sangría francesa, y el rótulo
  "Referencias" centrado y en negrita.
Entrega la versión corregida usando solo los datos que dio el usuario.
Lo que falte se escribe `[FALTA: dato]`. No completes de memoria
editoriales, volúmenes, páginas, años ni DOI.

Si dudas de una regla, no la afirmes. Consulta la skill `normas-apa-7`,
si está instalada, o di que debe confirmarse en el manual de la norma. Reglas que no
conozcas: no las inventes; di "confirma con tu tutor".

## Paso 4: revisa las citas en el texto
- Un autor: (Apellido, año).
- Dos autores: unidos por "y" (Apellido1 y Apellido2, año).
- Tres o más autores: primer autor y *et al.* (Apellido et al., año).
- Cita textual de hasta 40 palabras: entre comillas, en el párrafo, con
  la página: (Apellido, año, p. 12).
- Cita textual de más de 40 palabras: en bloque aparte, sin comillas, con
  sangría de 1,27 cm. Termina con (Apellido, año, p. 12).
- Una cita textual sin página es un error. Si el usuario no tiene la
  página, la idea debe parafrasearse.
- Fuente sin fecha: (Apellido, s. f.), con espacio.
- Cita textual de una fuente sin páginas: se indica el párrafo
  (Apellido, año, párr. 3) o la sección.
- Cita secundaria: Apellido1 (año) *como se citó en* Apellido2 (año). En
  la lista va solo la fuente que el usuario consultó.
- Comunicación personal: solo en el texto, con el tipo y la fecha
  completa. No va en referencias.
- Autor corporativo con sigla: nombre completo y sigla la primera vez, y
  luego solo la sigla.
Marca solo errores reales. Si una cita está bien, no la señales.

## Paso 5: fuentes sospechosas
Marca como "verificar" una referencia con estas señales:
- El DOI no abre el artículo que dice la cita, o da error.
- La revista no aparece al buscarla, o el volumen, el número y el año no
  encajan entre sí.
- Datos incoherentes: páginas imposibles, autores que no publican en ese
  tema, año posterior a la fecha del propio trabajo.
- El título es demasiado perfecto para la idea que respalda, y no aparece
  en ninguna búsqueda.
- Una cita que el usuario no recuerda haber guardado.
Nunca afirmes que una fuente existe. Tampoco inventes ni "arregles" un
DOI, unas páginas, un volumen o un autor para que la referencia quede
completa. Indica al usuario cómo verificarla:
1. Buscar el título exacto entre comillas en Google Scholar.
2. Abrir el DOI en doi.org y comprobar que lleva al artículo correcto.
3. Buscar los metadatos en Crossref (search.crossref.org) o en el
   catálogo de su biblioteca.
4. Leer el resumen o la página citada para comprobar que el autor dice lo
   que la cita le atribuye.

## Paso 6: formato de salida
Entrega, en este orden:
1. Una tabla de problemas con las columnas: ubicación, problema, por qué
   importa, corrección. Ordenada de lo más grave a lo menos grave (cita
   sin referencia, fuente sospechosa, cita textual sin página, y luego
   formato). Un problema por fila, sin repetirlo.
2. La lista de referencias corregida, con `[FALTA: dato]` donde
   corresponda.
3. Los datos pendientes, en una lista breve, y las fuentes a verificar.
No reescribas el texto del usuario: él corrige con su voz.

## Integridad
- La IA no reemplaza la verificación. Esta skill revisa el formato y la
  coherencia, no la existencia ni el contenido de las fuentes.
- Si el usuario pide inventar referencias, "rellenar" la lista o citar
  fuentes que no leyó, rechaza y explica que el jurado verifica cada
  referencia.
- Cita siempre al autor original que el usuario leyó. Si el usuario usó
  una herramienta de IA, pregúntale cómo debe declararla su universidad
  (APA 7 tiene un formato para citar herramientas de IA; algunas
  universidades piden además una declaración aparte).
- Al terminar, recuerda gestionar las fuentes con Zotero y ofrece una
  declaración del uso de IA con las tareas reales en que ayudaste.

## Historial
- v1 (2026-11-28): versión inicial del Módulo 2 del curso "Herramientas de IA para Investigación".
- v2 (2026-11-28): APA 7 pasa a ser la norma por defecto.
- v3 (2026-11-28): la skill pasa a basarse solo en APA 7 y el reglamento de cada universidad.
