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

## Fotos (Higgsfield, modelo nano_banana_2_1, 4:5, 1k: 1,5 créditos cada una)
- 3 fotos por caso: portada (placa 1), placa 2 y checklist (placa 7). Se declaran en caso.json → "fotos": {"1": {"archivo": "fotos/f1.png", "pos": "50% 30%"}, ...}.
- Fotos realistas, estilo documental, luz natural cálida, uruguayos de 30 a 60 años (jóvenes solo si el tema lo pide), ropa casual prolija, lugares reconocibles de Canelones y Montevideo.
- El protagonista tiene que verse igual en todas las fotos: describirlo igual en cada prompt (edad, barba, ropa) o pasar la foto anterior como referencia (image_references).
- Prohibido en la imagen: texto legible, carteles, logos de bancos o inmobiliarias, plata en efectivo, caras de sufrimiento exagerado.
- Portada y caption llevan "Imágenes generadas con IA" y la publicación se marca con is_ai_generated: true.

## Dónde se arma (importante)
El contenedor de Claude no descarga de los CDN de Higgsfield. Por eso el render se hace en el sandbox de Higgsfield (sandbox_exec): clonar este repo público, bajar las fotos con curl a casos/NN/fotos/, correr python3 tools/render.py (usa Playwright de Node ahí), subir las 8 placas con media_upload + curl PUT desde el mismo sandbox + media_confirm, y guardar las URLs públicas en casos/NN/urls.json (lo commitea Claude desde su contenedor). Windsor publica desde esas URLs.
