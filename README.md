# Catálogos de homogeneización de datos a nivel ageb por censo económico de INEGI.

Este repositorio tiene un archivo que permite generar relacionar el ageb de los censos económicos 1999, 2004, 2009, 2014, 2019 y 2024 a que sean equivalentes a los agebs 2024.

## Descripción del archivo catalogo_geoestadísto_1999_2024.xlsx

| Variable            | Definición |
|---------------------|------------|
| cve_ageb_2024       | Clave del AGEB actualizada a la delimitación territorial 2024.|
| ageb_original       | Clave del AGEB actualizada a la delimitación territorial acuerdo al censo analizado. |
| censo               | Censo relacionado a 2024 |

No se tiene información del censo 2024 dado que trivialmente serían los mismos valores.

## Procedimiento.

Para obtener el ageb equivalente se realizó un proceso espacial en el cual se obtuvo el centroide del ageb del censo original y se mapeo al ageb que lo contenía en 2024. Esto implica que N agebs en un periodo anterior a 2024 puede mapear a un ageb 2024.
