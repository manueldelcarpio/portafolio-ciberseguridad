# ============================================
# PROYECTO 03: ANALIZADOR DE IOC
# Autor: Yamir Manuel Del Carpio Meza
# Objetivo: Identificar indicadores de compromiso
# ============================================

import ipaddress
import platform


def mostrar_encabezado():

    print("=" * 55)
    print("          ANALIZADOR DE INDICADORES IOC")
    print("=" * 55)

    print(f"Sistema operativo: {platform.system()}")
    print("=" * 55)


def leer_ioc():

    print("\n[+] LECTURA DE INDICADORES IOC")
    print("=" * 55)

    with open("ioc_prueba.txt", "r", encoding="utf-8") as archivo:
        indicadores = archivo.readlines()

    print(f"Total de indicadores encontrados: {len(indicadores)}")

    for indicador in indicadores:
        print(indicador.strip())


def clasificar_ip(ip):

    try:
        direccion = ipaddress.ip_address(ip)

        if direccion.is_loopback:
            return "LOOPBACK"

        elif direccion in ipaddress.ip_network("203.0.113.0/24"):
            return "IP RESERVADA (DOCUMENTACION)"

        elif direccion.is_global:
            return "IP PUBLICA"

        elif direccion.is_private:
            return "IP PRIVADA"

        else:
            return "IP ESPECIAL O RESERVADA"

    except ValueError:
        return "IP NO VALIDA"


def analizar_ioc():

    print("\n[+] CLASIFICACION DE INDICADORES")
    print("=" * 55)

    with open("ioc_prueba.txt", "r", encoding="utf-8") as archivo:
        indicadores = archivo.readlines()

    for indicador in indicadores:

        ip = indicador.strip().replace("IP:", "").strip()

        resultado = clasificar_ip(ip)

        print(f"IP: {ip} | Clasificación: {resultado}")


def detectar_ioc_sospechosos():

    print("\n[+] DETECCION DE IOC SOSPECHOSOS")
    print("=" * 55)

    with open("ioc_prueba.txt", "r", encoding="utf-8") as archivo:
        indicadores = archivo.readlines()

    for indicador in indicadores:

        ip = indicador.strip().replace("IP:", "").strip()

        clasificacion = clasificar_ip(ip)

        if clasificacion == "IP PUBLICA":
            print(f"[ALERTA] Investigar indicador: {ip}")


if __name__ == "__main__":

    mostrar_encabezado()
    leer_ioc()
    analizar_ioc()
    detectar_ioc_sospechosos()

