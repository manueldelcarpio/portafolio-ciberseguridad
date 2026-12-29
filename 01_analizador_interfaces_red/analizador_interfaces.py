# ==========================================
# PROYECTO 01: ANALIZADOR DE INTERFACES DE RED
# Autor: Yamir Manuel Del Carpio Meza
# Objetivo: Analizar interfaces de red del equipo
# ==========================================

import psutil
import socket
import platform
import ipaddress
import io
from contextlib import redirect_stdout
from datetime import datetime

def clasificar_ipv4(ip):

    direccion = ipaddress.ip_address(ip)

    if direccion.is_loopback:
        return "LOOPBACK"

    elif direccion.is_link_local:
        return "APIPA (ENLACE LOCAL)"

    elif direccion.is_private:
        return "IP PRIVADA"

    elif direccion.is_global:
        return "IP PUBLICA"

    else:
        return "DIRECCION ESPECIAL"


def evaluar_interfaz(estado, ip):

    observaciones = []

    if not estado:
        observaciones.append("Interfaz sin estado disponible")

    elif not estado.isup:
        observaciones.append("Interfaz inactiva (DOWN)")

    if ip:

        direccion = ipaddress.ip_address(ip)

        if direccion.is_link_local:
            observaciones.append(
                "Revisar configuracion DHCP: direccion APIPA"
            )
    else:
        observaciones.append("Sin direccion IPv4")

    if not observaciones:
        observaciones.append("Sin observaciones iniciales")

    return observaciones


def clasificar_prioridad(observaciones):

    if any("DHCP" in obs for obs in observaciones):
        return "MEDIA"

    elif any("DOWN" in obs for obs in observaciones):
        return "BAJA"

    else:
        return "SIN ALERTAS"


def mostrar_encabezado():
    print("=" * 55)
    print("       ANALIZADOR DE INTERFACES DE RED")
    print("=" * 55)

    print(f"Sistema operativo: {platform.system()}")
    print(f"Equipo: {platform.node()}")

    print("=" * 55)


def analizar_interfaces():

    print("\n[+] ANALISIS DE INTERFACES DE RED")
    print("=" * 55)

    interfaces = psutil.net_if_addrs()
    estadisticas = psutil.net_if_stats()

    total = 0
    activas = 0
    inactivas = 0
    prioridad_media = 0
    sin_alertas = 0
    informe = io.StringIO()
    fecha_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    with redirect_stdout(informe):

        print("=" * 55)
        print("INFORME DE ANALISIS DE INTERFACES DE RED")
        print(f"Fecha de ejecucion: {fecha_hora}")
        print("=" * 55)
    
        for nombre, direcciones in interfaces.items():

            print(f"\nInterfaz: {nombre}")

            estado = estadisticas.get(nombre)

            if estado:
                if estado.isup:
                    print("Estado: UP (Activa)")
                    activas += 1
                else:
                    print("Estado: DOWN (Inactiva)")
                    inactivas += 1

            total += 1
   
            ipv4 = None
        
            for direccion in direcciones:

                if direccion.family == socket.AF_INET:
                    ipv4 = direccion.address

                    print(f"IPv4: {direccion.address}")

                    tipo_ip = clasificar_ipv4(direccion.address)

                    print(f"Clasificación: {tipo_ip}")

                elif direccion.family == psutil.AF_LINK:
                    print(f"MAC: {direccion.address}")

            observaciones = evaluar_interfaz(estado, ipv4)

            for observacion in observaciones:
                print(f"Observación: {observacion}")
            
            prioridad = clasificar_prioridad(observaciones)

            print(f"Prioridad: {prioridad}")

            if prioridad == "MEDIA":
                prioridad_media += 1
            elif prioridad == "SIN ALERTAS":
                sin_alertas += 1

        print("\n" + "=" * 55)
        print("RESUMEN EJECUTIVO")
        print("=" * 55)

        print(f"Total de interfaces: {total}")
        print(f"Interfaces activas: {activas}")
        print(f"Interfaces inactivas: {inactivas}")
        print(f"Prioridad MEDIA: {prioridad_media}")
        print(f"Sin alertas iniciales: {sin_alertas}")

    with open("informe_interfaces.txt", "w", encoding="utf-8") as archivo:
        archivo.write(informe.getvalue())

    print("\n[+] Informe generado: informe_interfaces.txt")


if __name__ == "__main__":

    mostrar_encabezado()
    analizar_interfaces()

