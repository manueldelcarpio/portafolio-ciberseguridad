# Proyecto 01: Analizador de Interfaces de Red con Python

## 1. Descripción

Herramienta de análisis básico de interfaces de red desarrollada con Python. Permite recopilar información de las interfaces disponibles en un equipo, identificar sus direcciones IP y MAC, comprobar su estado operativo y generar observaciones preliminares.

El programa también genera un informe automático en formato TXT con los resultados del análisis.

## 2. Objetivos

- Identificar las interfaces de red disponibles.
- Obtener direcciones IPv4 y MAC.
- Detectar interfaces activas e inactivas.
- Clasificar direcciones IPv4.
- Identificar configuraciones que requieren revisión.
- Asignar prioridades preliminares de revisión.
- Generar un resumen ejecutivo.
- Crear un informe automático en formato TXT.

## 3. Tecnologías y herramientas

- Python 3.
- psutil.
- socket.
- platform.
- ipaddress.
- Visual Studio Code.
- Windows.

**Dependencias:** `psutil` es la única biblioteca externa. Los demás módulos utilizados pertenecen a la biblioteca estándar de Python.

## 4. Funcionalidades

### Identificación de interfaces

- Nombre de las interfaces de red.
- Estado operativo UP o DOWN.
- Direcciones IPv4.
- Direcciones MAC.

### Clasificación de direcciones IP

- IP privada.
- IP pública.
- APIPA (enlace local).
- Loopback.
- Dirección especial.

### Evaluación preliminar

- Identificación de interfaces inactivas.
- Observaciones sobre direcciones APIPA.
- Clasificación de prioridades de revisión.
- Resumen de interfaces activas e inactivas.

### Generación de informes

El programa genera automáticamente el archivo `informe_interfaces.txt`, que contiene los resultados del análisis y la fecha y hora de ejecución.

## 5. Requisitos previos

Para ejecutar el proyecto se necesita:

- Windows.
- Python 3 instalado.
- pip, el gestor de paquetes de Python.
- Conexión a Internet para instalar la dependencia, si todavía no está instalada.

## 6. Instalación

**Paso 1.** Descargar o clonar el repositorio de GitHub.

**Paso 2.** Abrir una terminal y acceder a la carpeta del proyecto:

```powershell
cd 01_analizador_interfaces_red
```

**Paso 3.** Crear un entorno virtual:

```powershell
python -m venv .venv
```

**Paso 4.** Activar el entorno virtual:

```powershell
.\.venv\Scripts\Activate.ps1
```

**Paso 5.** Instalar la dependencia:

```powershell
python -m pip install psutil
```

## 7. Ejecución

Desde la terminal, dentro de la carpeta del proyecto, ejecutar:

```powershell
python analizador_interfaces.py
```

El programa comenzará a analizar las interfaces de red del equipo.

Al finalizar, mostrará los resultados en la terminal y generará automáticamente:

```text
informe_interfaces.txt
```

## 8. Estructura del proyecto

```text
01_analizador_interfaces_red/
│
├── analizador_interfaces.py
├── informe_interfaces.txt
└── README.md
```

El archivo `informe_interfaces.txt` se genera durante la ejecución. No es necesario crearlo manualmente.

## 9. Aplicación en un SOC Nivel 1

Este proyecto permite practicar tareas iniciales de reconocimiento y diagnóstico de interfaces de red.

Sus resultados pueden ayudar a identificar:

- Interfaces de red inactivas.
- Direcciones APIPA.
- Configuraciones que requieren comprobaciones adicionales.
- Información básica del entorno de red.

Los resultados son indicadores iniciales que requieren validación y análisis adicional. No constituyen por sí solos evidencia de un incidente de seguridad.

## 10. Limitaciones

- El análisis se limita a la información disponible en el equipo donde se ejecuta.
- Los resultados dependen de la configuración de red del sistema.
- La herramienta no realiza monitoreo continuo.
- Las observaciones generadas no sustituyen un análisis de seguridad especializado.

## 11. Autor

Yamir Manuel Del Carpio Meza

Proyecto desarrollado como parte de la formación práctica en Python aplicado a la ciberseguridad, orientada al perfil de Analista de Ciberseguridad SOC Nivel 1.