---
name: normas-icontec
description: Aplica y verifica las normas ICONTEC (Colombia) en trabajos de grado, tesis, monografías e informes. Cubre la NTC 1486 (presentación de trabajos escritos), la NTC 5613 (referencias bibliográficas) y la NTC 4490 (referencias de documentos electrónicos). Úsala siempre que mencionen ICONTEC, "normas Icontec", NTC 1486, NTC 5613, NTC 4490, o pidan formatear, citar o armar la bibliografía de un trabajo para una universidad colombiana que exige estas normas. También para convertir referencias de APA o Vancouver a ICONTEC.
---

# Normas ICONTEC

Las normas técnicas colombianas (NTC) del Instituto Colombiano de Normas Técnicas y Certificación (ICONTEC) que se usan en trabajos académicos son:

| Norma | Qué regula |
|---|---|
| NTC 1486 | Presentación de tesis, trabajos de grado y otros trabajos de investigación (formato, estructura, citas) |
| NTC 5613 | Referencias bibliográficas: contenido, forma y estructura |
| NTC 4490 | Referencias documentales para fuentes de información electrónicas |

Las NTC son documentos de pago y cada universidad publica su propia guía basada en ellas, a veces con cambios (márgenes, citación autor-fecha, fuente). **Si el estudiante tiene la guía de su universidad, esa manda sobre esta skill.** Cuando una regla de aquí no coincida con su guía, dilo y sigue la guía.

## Cómo trabajar

1. Pregunta (o deduce del documento) la universidad y si tiene guía propia. Si no la menciona, aplica las reglas de abajo.
2. Si hay un .docx, trabaja sobre una copia y cambia solo lo pedido. Para editar el archivo usa la skill `docx`.
3. Nunca inventes datos de una referencia (año, editorial, páginas, ISBN, DOI). Si falta un dato, déjalo marcado como `[falta: ciudad]` y avísalo.
4. Cierra con la lista de verificación del final y di qué quedó pendiente.

## Formato del documento (NTC 1486)

| Aspecto | Regla |
|---|---|
| Papel | Tamaño carta (21,59 × 27,94 cm), una sola cara |
| Márgenes | Superior 3 cm, izquierdo 3 cm, derecho 2 cm, inferior 3 cm. Si se empasta, el izquierdo puede ampliarse |
| Fuente | Una sola fuente legible en todo el trabajo, por lo general Arial 12 (también Times New Roman 12) |
| Interlineado | Sencillo (1,0) en el texto; un renglón en blanco (doble espacio) entre párrafos |
| Alineación | Texto justificado o alineado a la izquierda, sin sangría al iniciar párrafo |
| Numeración de páginas | Números arábigos, centrados, a unos 2 cm del borde inferior. La portada cuenta pero no lleva número visible |
| Capítulos | Cada título de primer nivel empieza en página nueva |

### Títulos y numeración

Se numeran con arábigos y puntos, sin punto después del último número, hasta el cuarto nivel:

| Nivel | Ejemplo | Formato |
|---|---|---|
| 1 | `1. INTRODUCCIÓN` / `2. MARCO TEÓRICO` | Mayúscula sostenida, negrita, centrado |
| 2 | `2.1 ANTECEDENTES` | Mayúscula sostenida, negrita, margen izquierdo |
| 3 | `2.1.1 Antecedentes nacionales` | Solo mayúscula inicial, negrita, margen izquierdo |
| 4 | `2.1.1.1 Estudios en Bogotá` | Solo mayúscula inicial, sin negrita, margen izquierdo |

No se numeran: portada, preliminares, introducción (en muchas guías), conclusiones, recomendaciones, bibliografía ni anexos. Si la universidad numera la introducción, respétalo.

## Estructura del trabajo

**Preliminares** (en este orden):

1. Cubierta o tapa (opcional; para trabajos empastados)
2. Portada
3. Página de aceptación (nota de aceptación con firmas del jurado y del director)
4. Dedicatoria (opcional)
5. Agradecimientos (opcional)
6. Contenido (tabla de contenido)
7. Listas especiales: tablas, figuras, anexos (cada una en página aparte)
8. Glosario (si hace falta)
9. Resumen (en español; muchas universidades piden también *abstract* y palabras clave)

**Cuerpo**: introducción, capítulos numerados (planteamiento del problema, objetivos, justificación, marco teórico, metodología, resultados, análisis), conclusiones y recomendaciones.

**Complementarios**: bibliografía (o referencias bibliográficas), bibliografía complementaria (si se usa), índice (opcional), anexos.

### Portada

Toda en mayúscula sostenida, centrada y distribuida en la página:

```
TÍTULO DEL TRABAJO: SUBTÍTULO

NOMBRES Y APELLIDOS DEL AUTOR

Trabajo de grado presentado como requisito para optar al título de
[título académico]

Director
NOMBRES Y APELLIDOS
[título académico del director]

NOMBRE DE LA UNIVERSIDAD
FACULTAD DE ______
PROGRAMA / DEPARTAMENTO DE ______
CIUDAD
AÑO
```

La cubierta lleva lo mismo sin la línea del requisito ni el director. No inventes nombres de director, jurado ni títulos académicos: deja `____` si faltan.

## Citas en el texto (NTC 1486)

- **Cita corta** (hasta unos cinco renglones): dentro del párrafo, entre comillas.
- **Cita larga** (más de cinco renglones): en párrafo aparte, sin comillas, con interlineado sencillo y sangría a ambos lados. Varias guías usan 40 palabras como límite; sigue la de la universidad.
- **Sistema de citación.** La NTC 1486 usa tradicionalmente la **nota al pie**: un número en superíndice al final de la cita (¹) remite a una nota al pie con la referencia y la página. Muchas universidades aceptan o exigen el sistema **autor-fecha** entre paréntesis (Apellido, año, p. 45). Usa un solo sistema en todo el trabajo.
- En notas al pie, cuando la fuente se repite seguida se usa *Ibid.* con la página; si se repite más adelante, `APELLIDO, Op. cit., p. 45`.
- Paráfrasis: también lleva su llamada (número o autor-fecha).

Ejemplo de nota al pie:

> ¹ HERNÁNDEZ SAMPIERI, Roberto; FERNÁNDEZ COLLADO, Carlos y BAPTISTA LUCIO, Pilar. Metodología de la investigación. 6 ed. México: McGraw-Hill, 2014. p. 92.

## Referencias bibliográficas (NTC 5613 y NTC 4490)

**Reglas generales**

- Título de la sección: BIBLIOGRAFÍA (o REFERENCIAS BIBLIOGRÁFICAS si solo se listan las citadas). Si se agregan fuentes consultadas pero no citadas, van en BIBLIOGRAFÍA COMPLEMENTARIA.
- Orden alfabético por el primer apellido del autor; si el autor se repite, en orden cronológico.
- Interlineado sencillo dentro de cada referencia y un renglón en blanco entre referencias, alineadas al margen izquierdo.
- Apellidos en **MAYÚSCULA SOSTENIDA**, seguidos de coma y el nombre: `GARCÍA MÁRQUEZ, Gabriel.`
- Dos o tres autores: separados por punto y coma, el último con "y": `PÉREZ, Ana; GÓMEZ, Luis y RUIZ, Marta.`
- Más de tres autores: el primero y *et al.*: `PÉREZ, Ana, et al.`
- Autor corporativo: el nombre de la entidad en mayúsculas, con sus dependencias en orden jerárquico: `COLOMBIA. MINISTERIO DE EDUCACIÓN NACIONAL.`
- La edición se indica desde la segunda: `2 ed.`
- Sin fecha: `s.f.`; sin lugar: `s.l.`; sin editorial: `s.n.`

**Modelos**

| Tipo | Estructura |
|---|---|
| Libro | APELLIDO, Nombre. Título: subtítulo. Edición. Ciudad: Editorial, año. número de páginas p. (Serie; número). ISBN |
| Capítulo de libro | APELLIDO, Nombre. Título del capítulo. En: APELLIDO, Nombre (ed.). Título del libro. Ciudad: Editorial, año. p. inicial-final |
| Artículo de revista | APELLIDO, Nombre. Título del artículo. En: Título de la revista. Ciudad. Vol., no. (mes, año); p. inicial-final. ISSN |
| Tesis o trabajo de grado | APELLIDO, Nombre. Título. Trabajo de grado (título académico). Ciudad: Universidad. Facultad. Programa, año. número de páginas p. |
| Norma o ley | PAÍS. ENTIDAD. Número y nombre de la norma (fecha). Título. Ciudad: Editor, año |
| Documento electrónico (NTC 4490) | APELLIDO, Nombre. Título [en línea]. Ciudad: Editor, año. [Consultado el día de mes de año]. Disponible en: <URL> |
| Artículo electrónico | APELLIDO, Nombre. Título del artículo. En: Título de la revista [en línea]. Vol., no. (año); p. inicial-final. [Consultado el día de mes de año]. Disponible en: <URL o DOI> |

**Ejemplos**

> HERNÁNDEZ SAMPIERI, Roberto; FERNÁNDEZ COLLADO, Carlos y BAPTISTA LUCIO, Pilar. Metodología de la investigación. 6 ed. México: McGraw-Hill, 2014. ISBN 978-1-4562-2396-0.

> COLOMBIA. CONGRESO DE LA REPÚBLICA. Ley 30 (28, diciembre, 1992). Por la cual se organiza el servicio público de la Educación Superior. Diario Oficial. Bogotá, D.C., 1992. no. 40.700.

Antes de entregar una referencia de ejemplo como real, comprueba que los datos sean correctos; si no puedes comprobarlos, dilo.

## Convertir desde APA 7

| APA 7 | ICONTEC |
|---|---|
| Apellido, N. (2020). | APELLIDO, Nombre. |
| Título en cursiva | Título sin cursiva (en muchas guías), seguido de punto |
| Año después del autor | Año al final del pie de imprenta: `Ciudad: Editorial, 2020.` |
| Sin ciudad de publicación | Agrega la ciudad (búscala; si no la sabes, `[falta: ciudad]`) |
| https://doi.org/... | `Disponible en: <https://doi.org/...>` con fecha de consulta |
| Hasta 20 autores | Más de tres: primero y *et al.* |

## Lista de verificación

- [ ] Márgenes 3-3-2-3 cm, tamaño carta, una sola fuente
- [ ] Interlineado sencillo con doble espacio entre párrafos
- [ ] Títulos numerados con el formato de cada nivel y capítulos en página nueva
- [ ] Preliminares completos y en orden; portada con todos los datos
- [ ] Un solo sistema de citación en todo el trabajo
- [ ] Cada cita tiene su referencia y cada referencia fue citada (o está en bibliografía complementaria)
- [ ] Apellidos en mayúscula sostenida, orden alfabético, edición desde la 2.ª
- [ ] Fuentes electrónicas con "[en línea]", fecha de consulta y "Disponible en:"
- [ ] Datos faltantes marcados y avisados, nunca inventados
