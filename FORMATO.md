# Historias de la inmo — carrusel semanal de Callejas & Reimundo

Se publica los martes en @cyrnegociosinmobiliarios (cuenta Windsor.ai 17841477375837482).

## Concepto
Un caso por semana, contado en 8 placas de 1080x1350, para que la gente deslice hasta el final:
1. Gancho con un número o situación fuerte (placa oscura).
2-3. La historia, cada placa termina en una frase que deja picando la siguiente.
4. Una cita corta en celeste: el giro del caso.
5-6. Consecuencia.
7. Checklist de 4 puntos: la lección que se guarda.
8. Cierre con llamado a escribir al 098 981 785.

## Reglas
- Español rioplatense, tono vendedor pero directo. Precios en U$S. Uruguay (Canelones y Montevideo).
- Los casos son ilustrativos: personajes y cifras inventados pero verosímiles. Siempre llevan "Caso ilustrativo, basado en situaciones frecuentes." en la portada y en el caption. Nunca presentarlos como clientes reales.
- La lección tiene que ser correcta y general; nada de asesoramiento legal o impositivo específico ni datos que no se puedan verificar.
- Ortografía cuidada. Resaltados con <span class="mk cel">…</span> (celeste) o <span class="mk ter">…</span> (terracota), máximo uno por placa.
- Temas rotan entre compra, venta, alquiler, préstamos, cooperativas, garantías, tasación, herencias, gastos de escritura. No repetir un tema de publicados.md.

## Cómo se arma
- Contenido en casos/NN/caso.json (ver casos/01 como modelo).
- python3 tools/render.py casos/NN/caso.json (necesita playwright + chromium y Pillow).
- Las imágenes se sirven desde https://raw.githubusercontent.com/rafarei54/cyr-instagram/main/casos/NN/01.jpg …
