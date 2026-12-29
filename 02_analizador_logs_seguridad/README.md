# Proyecto 02: Analizador de Logs de Seguridad con Python

## 1. Descripción

Herramienta de análisis de registros (logs) de seguridad desarrollada con Python. Permite procesar registros de autenticación e identificar eventos que podrían requerir una investigación adicional.

El programa identifica intentos fallidos de inicio de sesión, contabiliza eventos por dirección IP, reconoce cuentas bloqueadas y genera un informe automático en formato TXT.

## 2. Objetivos

- Leer y procesar archivos de registros de seguridad.
- Identificar intentos fallidos de autenticación.
- Contabilizar intentos fallidos por dirección IP.
- Reconocer patrones de autenticación repetitiva.
- Identificar eventos de cuentas bloqueadas.
- Generar un resumen ejecutivo.
- Crear informes automáticos.
- Practicar tareas iniciales de análisis propias de un SOC Nivel 1.

## 3. Tecnologías y herramientas

- Python 3.
- Visual Studio Code.
- PowerShell.
- Módulos de la biblioteca estándar de Python.

**Dependencias:** el proyecto no requiere instalar bibliotecas externas.

## 4. Funcionalidades

### Lectura y procesamiento de registros

- Apertura y lectura del archivo `logs_seguridad.txt`.
- Procesamiento de los registros.
- Identificación del total de eventos analizados.

### Detección de eventos

- Identificación de eventos `LOGIN_FAILED`.
- Identificación de eventos `ACCOUNT_LOCKED`.

### Análisis por dirección IP

- Conteo de intentos fallidos.
- Identificación de direcciones IP con actividad repetitiva.
- Generación de alertas preliminares ante posibles patrones de fuerza bruta.

### Validación de registros

- Comprobación de la estructura de los registros.
- Detección de registros mal formados.
- Generación de advertencias para registros inválidos.
- Continuación del análisis sin interrumpir la ejecución.

### Resumen ejecutivo

El programa presenta información como:

- Total de registros procesados.
- Número de intentos fallidos.
- Número de cuentas bloqueadas.
- Actividad identificada por dirección IP.

### Generación de informes

Creación automática del archivo `informe_logs.txt`, con los resultados obtenidos durante el análisis.

## 5. Requisitos previos

Para ejecutar el proyecto se necesita:

- Windows.
- Python 3 instalado.
- pip, incluido normalmente con Python.
- Visual Studio Code o cualquier editor de código.
- PowerShell o una terminal compatible.

No es necesario instalar bibliotecas externas.

## 6. Instalación

**Paso 1.** Clonar el repositorio:

```powershell
git clone https://github.com/manueldelcarpio/portafolio-ciberseguridad.git
```

**Paso 2.** Acceder a la carpeta del proyecto:

```powershell
cd portafolio-ciberseguridad
cd 02_analizador_logs_seguridad
```

**Paso 3.** Ejecutar el analizador:

```powershell
python analizador_logs.py
```

El archivo `logs_seguridad.txt` debe encontrarse en la carpeta del proyecto para que el programa pueda procesarlo.

## 7. Ejecución

Al ejecutar el programa:

```powershell
python analizador_logs.py
```

El analizador procesa los registros, presenta los resultados en la terminal y genera automáticamente:

```text
informe_logs.txt
```

El informe contiene los resultados obtenidos durante la ejecución.

## 8. Estructura del proyecto

```text
02_analizador_logs_seguridad/
│
├── analizador_logs.py
├── logs_seguridad.txt
├── informe_logs.txt
└── README.md
```

- `analizador_logs.py`: código fuente del analizador.
- `logs_seguridad.txt`: archivo de registros utilizado como entrada de prueba.
- `informe_logs.txt`: informe generado automáticamente.
- `README.md`: documentación del proyecto.

## 9. Prueba funcional

Se realizaron pruebas agregando registros de autenticación fallida para comprobar que el programa actualizara sus resultados.

En una de las ejecuciones de prueba se obtuvieron los siguientes resultados:

- Total de registros: 9.
- Intentos fallidos: 5.
- Cuentas bloqueadas: 1.
- Intentos fallidos asociados a una misma dirección IP: 4.

Estos valores corresponden a una ejecución de prueba y pueden variar cuando se modifican los registros de entrada.

## 10. Aplicación en un SOC Nivel 1

Este proyecto permite practicar actividades iniciales de análisis de registros de seguridad, entre ellas:

- Identificación de eventos de autenticación fallida.
- Revisión de actividad repetitiva por dirección IP.
- Identificación de cuentas bloqueadas.
- Reconocimiento de patrones que requieren investigación.
- Elaboración de informes técnicos.

Los resultados pueden ayudar a identificar comportamientos que merecen revisión y posterior escalamiento.

Las alertas generadas son indicadores preliminares. Deben contrastarse con el contexto del usuario, los registros adicionales y otras fuentes de información. No constituyen por sí solas una confirmación de un incidente de seguridad.

## 11. Limitaciones

- El análisis se realiza sobre el archivo de registros proporcionado.
- No existe monitoreo continuo de eventos en tiempo real.
- La herramienta no sustituye un SIEM.
- Los patrones detectados requieren validación adicional.
- No realiza correlación avanzada de múltiples fuentes de eventos.

## 12. Autor

Yamir Manuel Del Carpio Meza

Proyecto desarrollado como parte de la formación práctica en Python aplicado a la ciberseguridad, orientada al perfil de Analista de Ciberseguridad SOC Nivel 1.