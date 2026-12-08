---
name: normas-vancouver
description: Aplica, corrige y verifica el estilo Vancouver (ICMJE / NLM, "Citing Medicine") en español, con citas numeradas en el texto y lista de referencias ordenada por aparición. Úsala siempre que el usuario mencione Vancouver, "normas Vancouver", estilo numérico, citas numeradas, ICMJE, NLM, referencias de ciencias de la salud (medicina, enfermería, fisioterapia, odontología, salud pública), o pida citar, referenciar, revisar o corregir bibliografía en ese estilo, aunque no diga "Vancouver" explícitamente pero hable de citas con números [1], (1) o superíndice. También cuando pida convertir referencias de APA, ICONTEC u otro estilo a Vancouver, o citar páginas web, leyes, tesis, informes de organismos de salud o herramientas de IA en Vancouver.
---

# Normas Vancouver

Vancouver es un estilo **numérico**: cada fuente recibe un número según el orden en que aparece por primera vez en el texto, y la lista de referencias sigue ese mismo orden (no el alfabético). Nació de las recomendaciones del International Committee of Medical Journal Editors (ICMJE) y se detalla en *Citing Medicine* de la National Library of Medicine (NLM). Esta skill sirve para que el trabajo del usuario sea consistente y verificable; los errores típicos son numeración que no coincide con la lista, autores mal abreviados, abreviaturas de revista inventadas y mezcla de formatos de cita.

## Flujo de trabajo

1. **Identificar la tarea**: citar en el texto, construir o corregir la lista, o convertir desde otro estilo.
2. **Leer la referencia necesaria** (solo la que aplique):
   - Numeración, formatos de cita (corchetes, paréntesis, superíndice), rangos y casos especiales → `references/citas-en-texto.md`
   - Entradas de la lista por tipo de fuente (artículo, libro, capítulo, web, tesis, norma, informe, IA, etc.), reglas de autores y abreviaturas de revistas → `references/lista-de-referencias.md`
3. **Trabajar con los datos reales** de la fuente. Si falta un dato imprescindible (año, volumen, páginas, DOI, URL, fecha de consulta), pedirlo o dejar `[FALTA: …]`. Nunca inventar DOI, páginas, volúmenes ni abreviaturas de revista: en trabajos de salud, una referencia fabricada es un problema de integridad científica.
4. **Entregar** el resultado y una nota corta con lo corregido y la regla aplicada.
5. **Verificar la coherencia cruzada** (lista de verificación al final).

## Decisiones que conviene confirmar una sola vez

Preguntar solo si no se deduce del contexto, y mantener la respuesta durante la conversación:

- **Forma del número en el texto**: corchetes [1], paréntesis (1) o superíndice¹. Si el usuario no dice nada y no hay guía institucional, usar corchetes cuadrados [1] y avisarlo en una línea. Lo importante es no mezclar.
- **Cuántos autores listar**: la práctica más extendida es listar hasta 6 autores y, si hay más, los 6 primeros seguidos de "et al."; algunas instituciones y la guía actual de NLM piden listar todos. Preguntar o seguir la guía institucional; por defecto, regla de los 6.
- **Guía institucional**: muchas universidades publican su propia adaptación de Vancouver (puntuación, uso de [Internet], "citado", "Disponible en"). Si el usuario tiene una, prevalece y se señala dónde difiere de esta skill.
- **Fecha de consulta**: obligatoria en las fuentes en línea sin versión estable (webs, documentos que cambian); en artículos con DOI suele omitirse. Seguir la institución.

## Principios que evitan la mayoría de errores

- **Numeración por primera aparición**: el primer trabajo citado es el 1, el siguiente nuevo es el 2, y así. Si se vuelve a citar una fuente, **se reutiliza su número**; nunca se crea una entrada nueva ni se usa "Ibid." u "Op. cit.".
- **Coherencia absoluta**: cada número del texto corresponde a una entrada, y cada entrada se cita al menos una vez. Si se agrega o elimina una cita en medio del texto, hay que renumerar todo lo que sigue.
- **Autores sin puntos**: Apellido seguido de iniciales sin puntos ni espacios (Gómez JA). Separados por comas; el punto cierra el bloque de autores.
- **Títulos sin cursiva ni comillas**; solo mayúscula inicial y nombres propios. Los títulos de revista van **abreviados** según el catálogo de la NLM, sin puntos y sin cursiva. Si no se encuentra la abreviatura oficial, escribir el título completo (mejor que inventar una).
- **Sin sangría ni negrita** en los datos; la lista es numerada. Estilo sobrio, la puntuación hace el trabajo.
- **Puntuación final**: la entrada termina en punto, excepto cuando el último elemento es un DOI o una URL (no lleva punto final).
- **Fuentes en línea**: llevan [Internet], la fecha de consulta entre corchetes ("[citado 2026 oct 9]") y "Disponible en:" antes de la URL.

## Formato de respuesta

Adaptar al pedido, pero por defecto:

- **Si el usuario pide referencias corregidas o nuevas**: entregar la lista numerada final lista para copiar (en el orden de aparición, o en el orden dado si el orden de citación no se conoce, avisando de esa limitación) y debajo una tabla breve de "qué cambié" con la regla.
- **Si pide revisar un texto con citas**: señalar cada problema con la cita original, la corregida y el motivo; agrupar los errores repetidos. Comprobar que la numeración sea consecutiva por primera aparición.
- **Si pide convertir desde APA**: reordenar la lista por aparición, renumerar las citas del texto y reconstruir cada entrada (autores sin puntos, revista abreviada, formato año;vol(núm):págs). No basta con mover signos de puntuación.
- **Si el usuario adjunta un .docx**: aplicar los cambios en el mismo archivo con la skill de docx, conservando el resto del contenido, y devolver el archivo.
- **Si faltan datos**: listar al final qué falta por referencia.
- Responder en español, tono directo y sin explicar toda la norma si solo pidió corregir unas referencias.

## Lista de verificación final

1. ¿Los números del texto aparecen en orden creciente de primera aparición (1, 2, 3…) sin saltos ni duplicados?
2. ¿Cada número corresponde a la fuente correcta y cada entrada se cita al menos una vez?
3. ¿Autores como "Apellido Iniciales" sin puntos, con la regla de 6 autores aplicada igual en toda la lista?
4. ¿Revistas abreviadas según NLM (o completas si no hay abreviatura oficial), sin puntos ni cursivas?
5. ¿Formato año;volumen(número):páginas en los artículos, y páginas finales abreviadas (123-9) de forma uniforme?
6. ¿Fuentes en línea con [Internet], fecha de consulta y "Disponible en:" cuando corresponde?
7. ¿DOI en la forma `doi: 10.xxxx/xxxxx` y sin punto final después de DOI o URL?
8. ¿Un solo estilo de número en el texto ([ ], ( ) o superíndice) en todo el documento?
