Proyecto 04 – Analizador de Tráfico de Red con Python y Scapy

Descripción

Herramienta desarrollada en Python que permite capturar y analizar paquetes de red utilizando la biblioteca Scapy.

El proyecto tiene como finalidad practicar fundamentos de análisis de tráfico de red y desarrollar habilidades iniciales relacionadas con el trabajo de un Analista de Ciberseguridad SOC Nivel 1.

Objetivos

Capturar paquetes de red.

Identificar direcciones IP de origen y destino.

Reconocer protocolos IPv4, TCP y UDP.

Identificar posibles servicios mediante los puertos de comunicación.

Detectar comunicaciones que utilizan puertos sensibles.

Generar estadísticas básicas del tráfico capturado.

Crear un informe de resultados en formato TXT.

Tecnologías utilizadas

Python 3

Scapy 2.8.0

Npcap 1.79

Visual Studio Code

Sistema operativo Windows

Funcionalidades

Captura de paquetes: captura hasta 10 paquetes o finaliza después de 20 segundos.

Análisis de tráfico: identifica información de paquetes IPv4, TCP y UDP.

Identificación de servicios: reconoce servicios asociados a determinados puertos, como HTTP, HTTPS, SSH, DNS y RDP.

Detección de puertos sensibles: identifica comunicaciones TCP relacionadas con SSH (22), Telnet (23), SMB (445) y RDP (3389).

Estadísticas: contabiliza paquetes capturados, IPv4, TCP, UDP, HTTPS, DNS y otros.

Generación de alertas: informa sobre coincidencias con los puertos sensibles configurados.

Informe automático: genera el archivo informe_trafico.txt con los resultados del análisis.

Estructura del proyecto

04_analizador_trafico_red/
│
├── analizador_trafico.py
├── informe_trafico.txt
└── README.md

Ejecución

Desde la terminal de Visual Studio Code, ejecutar:

python analizador_trafico.py

La captura de tráfico puede requerir permisos adecuados y una configuración compatible de Npcap.

Consideraciones técnicas

La identificación de servicios se basa principalmente en los números de puerto; no confirma por sí sola el servicio o aplicación real.

La detección de puertos sensibles representa una señal para investigar, no una confirmación de actividad maliciosa.

Las estadísticas contabilizan paquetes individuales, no conexiones o sesiones únicas.

La prueba controlada de puertos sensibles utiliza un paquete sintético en memoria y no lo transmite por la red.

Esta herramienta es un ejercicio introductorio y no sustituye una plataforma SIEM ni un sistema de monitoreo continuo.

Aplicación en un entorno SOC Nivel 1

Este proyecto permite practicar habilidades iniciales de un analista SOC:

Observación del tráfico de red.

Identificación de protocolos y puertos.

Reconocimiento de comunicaciones que requieren revisión.

Interpretación de alertas preliminares.

Elaboración de informes técnicos.

Estado del proyecto

Completado.