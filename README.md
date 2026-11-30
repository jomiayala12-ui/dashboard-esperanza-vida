# Esperanza de vida en el mundo (2000-2015)

Dashboard interactivo hecho con Streamlit para la Tarea 4 del curso *Programación para el análisis de datos* (UNAD).

## Descripción

Este proyecto convierte el análisis exploratorio de datos (EDA) de la Tarea 3 en un dashboard interactivo pensado para personas que no saben estadística. Permite explorar cómo cambia la esperanza de vida entre países desarrollados y en desarrollo y qué indicadores (como la escolaridad) se asocian con vivir más años.

Se usó el dataset **Life Expectancy (WHO)**, con datos de la Organización Mundial de la Salud y las Naciones Unidas para 193 países entre 2000 y 2015 (2.938 registros país-año y 22 variables). Se eligió por su relevancia en salud pública y porque combina variables de salud, educación y economía.

> BORRADOR: revisa y ajusta estos párrafos con tus propias palabras antes de entregar.

## Captura del dashboard

![Captura del dashboard](captura.png)

## Dashboard publicado

https://TU-APP.streamlit.app  <!-- reemplaza por tu URL real tras publicar -->

## Hallazgos principales

- Los países desarrollados tienen en promedio 79,2 años de esperanza de vida y los países en desarrollo 67,1: unos 12 años de diferencia (prueba t de Welch, p < 0,05).
- Más años de escolaridad se asocian con mayor esperanza de vida (r = 0,75); la mortalidad adulta se asocia en sentido contrario (r = -0,70). Son asociaciones, no prueban causalidad.
- La esperanza de vida promedio subió de 66,8 años en 2000 a 71,6 en 2015, y la brecha entre grupos pasó de unos 12,2 a unos 11 años.
- El PIB tiene valores extremos: el método IQR detectó 365 registros atípicos de 2.490 con dato (14,66 %).
- Limitaciones: hay datos faltantes y cada país aparece varias veces (una por año).

## Cómo ejecutarlo en tu computador

1. Instala Python 3.
2. Descarga este repositorio (botón verde **Code** > **Download ZIP**) y descomprímelo.
3. En la terminal, entra a la carpeta: `cd ruta/de/la/carpeta`
4. Instala las librerías: `pip install -r requirements.txt`
5. Ejecuta: `streamlit run app.py`
6. Abre http://localhost:8501

## Autor

José Miguel Ayala Pérez · Programación para el análisis de datos (203008069), Grupo 20 · Universidad Nacional Abierta y a Distancia (UNAD) · Diciembre de 2026
