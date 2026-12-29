# Proyecto 03: Analizador de Indicadores de Compromiso (IOC) con Python

## 1. Descripción

Herramienta de análisis básico de ciberseguridad desarrollada con Python para leer, validar y clasificar indicadores de compromiso (IOC), utilizando direcciones IPv4 como datos de ejemplo.

El programa procesa un archivo de indicadores, identifica diferentes categorías de direcciones IP y genera alertas preliminares para aquellas direcciones públicas que requieren investigación.

## 2. Objetivos

- Leer indicadores de compromiso desde un archivo de texto.
- Validar direcciones IPv4.
- Clasificar direcciones públicas, privadas, loopback y especiales o reservadas.
- Identificar direcciones IP con formato inválido.
- Generar alertas preliminares para indicadores públicos.
- Practicar tareas iniciales de análisis de IOC propias de un SOC Nivel 1.

## 3. Tecnologías y herramientas

- Python 3.
- Biblioteca estándar `ipaddress`.
- Biblioteca estándar `platform`.
- Visual Studio Code.
- PowerShell.
- Windows.

**Dependencias:** el proyecto no requiere instalar bibliotecas externas.

## 4. Funcionalidades

### Lectura de indicadores

- Apertura y lectura del archivo `ioc_prueba.txt`.
- Conteo de indicadores encontrados.
- Procesamiento individual de cada registro.

### Validación y clasificación de direcciones IP

El programa utiliza el módulo `ipaddress` para clasificar las direcciones IPv4 en:

- IP pública.
- IP privada.
- IP loopback.
- IP reservada para documentación (`203.0.113.0/24`).
- IP especial o reservada.
- IP no válida.

### Detección preliminar de IOC

- Identificación de direcciones IP públicas.
- Generación de alertas para investigar los indicadores identificados como públicos.
- Presentación de resultados en la terminal.

**Importante:** una dirección IP pública no constituye por sí sola evidencia de actividad maliciosa. Su clasificación indica que puede requerir investigación adicional.

## 5. Requisitos previos

Para ejecutar el proyecto se necesita:

- Windows.
- Python 3 instalado.
- Visual Studio Code o cualquier editor de código.
- PowerShell o una terminal compatible.

No es necesario instalar bibliotecas externas.

## 6. Instalación y ejecución

### Paso 1. Clonar el repositorio

```powershell
git clone https://github.com/manueldelcarpio/portafolio-ciberseguridad.git
```

### Paso 2. Acceder a la carpeta del proyecto

```powershell
cd portafolio-ciberseguridad
cd 03_analizador_ioc
```

### Paso 3. Ejecutar el analizador

```powershell
python analizador_ioc.py
```

El archivo `ioc_prueba.txt` debe permanecer en la misma carpeta que el programa para que pueda leer los indicadores.

## 7. Estructura del proyecto

```text
03_analizador_ioc/
│
├── analizador_ioc.py
├── ioc_prueba.txt
└── README.md
```

- `analizador_ioc.py`: código fuente del analizador.
- `ioc_prueba.txt`: archivo de indicadores utilizado como entrada.
- `README.md`: documentación del proyecto.

## 8. Prueba funcional

Se realizaron pruebas utilizando siete indicadores de ejemplo:

- 3 direcciones IP públicas.
- 1 dirección IP privada.
- 1 dirección IP reservada para documentación.
- 1 dirección IP loopback.
- 1 indicador con formato inválido.

**Resultado de la prueba:** el programa clasificó los siete indicadores y generó tres alertas preliminares para las direcciones IP públicas.

Los resultados corresponden a una ejecución de prueba y pueden variar cuando se modifica el archivo de entrada.

## 9. Aplicación en un SOC Nivel 1

Este proyecto permite practicar actividades iniciales relacionadas con:

- Identificación y validación de indicadores de compromiso.
- Clasificación de direcciones IPv4.
- Reconocimiento de indicadores que requieren investigación.
- Recopilación de información para un análisis posterior.
- Generación de alertas preliminares.

En un entorno SOC, estos resultados pueden servir como punto de partida para contrastar los indicadores con fuentes de inteligencia de amenazas y otras herramientas de seguridad.

## 10. Limitaciones

- El programa analiza direcciones IPv4 proporcionadas mediante un archivo de texto.
- No consulta fuentes externas de inteligencia de amenazas.
- No determina automáticamente si una dirección IP es maliciosa.
- No realiza análisis de dominios, URLs ni hashes.
- No realiza monitoreo continuo ni correlación avanzada de eventos.
- Las alertas generadas requieren validación y análisis de contexto.

## 11. Autor

**Yamir Manuel Del Carpio Meza**

Proyecto desarrollado como parte de la formación práctica en Python aplicado a la ciberseguridad, orientada al perfil de Analista de Ciberseguridad SOC Nivel 1.