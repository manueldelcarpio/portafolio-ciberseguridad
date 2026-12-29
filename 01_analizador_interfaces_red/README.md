Proyecto 01: Analizador de Interfaces de Red con Python

1. Descripción

Proyecto práctico de ciberseguridad desarrollado con Python para identificar, analizar y evaluar las interfaces de red de un equipo.

El programa recopila información de las interfaces, clasifica direcciones IPv4, identifica estados operativos y genera observaciones sobre posibles situaciones que requieren revisión.

2. Objetivos

Identificar las interfaces de red disponibles.

Obtener direcciones IPv4 y MAC.

Detectar interfaces activas e inactivas.

Clasificar direcciones IPv4.

Identificar configuraciones que requieren revisión.

Asignar prioridades de revisión.

Generar un resumen ejecutivo.

Crear un informe automático en formato TXT.

3. Herramientas utilizadas

Python 3.

Visual Studio Code.

Biblioteca psutil.

Biblioteca socket.

Biblioteca ipaddress.

Biblioteca platform.

Biblioteca datetime.

Biblioteca io.

4. Funcionalidades

Identificación de interfaces de red.

Detección de estados UP y DOWN.

Identificación de direcciones IPv4 y MAC.

Clasificación de direcciones IP:

IP privada.

IP pública.

APIPA (enlace local).

Loopback.

Dirección especial.

Evaluación de observaciones.

Clasificación de prioridades.

Generación de resumen ejecutivo.

Generación de informes con fecha y hora.

5. Ejecución

Desde la terminal de Visual Studio Code:

python analizador_interfaces.py

El programa genera automáticamente el archivo:

informe_interfaces.txt

6. Archivos del proyecto

analizador_interfaces.py: código fuente del analizador.

informe_interfaces.txt: informe generado durante la ejecución.

README.md: documentación del proyecto.

7. Aplicación en un SOC Nivel 1

Este proyecto permite practicar tareas iniciales de reconocimiento y diagnóstico de interfaces de red.

Puede apoyar la identificación de interfaces inactivas, direcciones APIPA y configuraciones que requieren comprobaciones adicionales.

Los resultados son indicadores iniciales y no constituyen por sí solos evidencia de un incidente de seguridad.

8. Autor

Yamir Manuel Del Carpio Meza

Proyecto desarrollado como parte de la formación práctica en Python aplicado a la ciberseguridad, orientada al perfil de Analista de Ciberseguridad SOC Nivel 1.