# ============================================
# PROYECTO 04: ANALIZADOR DE TRAFICO DE RED
# Autor: Yamir Manuel Del Carpio Meza
# ============================================

import scapy.all as scapy
import platform
from datetime import datetime

def identificar_servicio(protocolo, puerto):

    if protocolo == "TCP":

        servicios = {
            21: "FTP",
            22: "SSH",
            25: "SMTP",
            80: "HTTP",
            443: "HTTPS",
            3389: "RDP",
            8009: "SERVICIO TCP 8009"
        }

    elif protocolo == "UDP":

        servicios = {
            53: "DNS",
            67: "DHCP",
            68: "DHCP",
            123: "NTP",
            161: "SNMP"
        }

    else:
        return "PROTOCOLO NO IDENTIFICADO"

    return servicios.get(puerto, "PUERTO NO CLASIFICADO")


def mostrar_encabezado():

    print("=" * 55)
    print("       ANALIZADOR DE TRAFICO DE RED")
    print("=" * 55)

    print(f"Sistema operativo: {platform.system()}")
    print(f"Version: {platform.version()}")

    print("=" * 55)


def listar_interfaces():

    print("\n[+] INTERFACES DE RED DISPONIBLES")
    print("=" * 55)

    interfaces = scapy.get_if_list()

    for interfaz in interfaces:
        print(f"Interfaz: {interfaz}")

    print(f"\nTotal de interfaces: {len(interfaces)}")


def capturar_paquetes():

    print("\n[+] CAPTURA DE TRAFICO DE RED")
    print("=" * 55)

    print("Capturando 10 paquetes...")

    paquetes = scapy.sniff(count=10, timeout=20)

    print(f"\nTotal de paquetes capturados: {len(paquetes)}")

    for paquete in paquetes:

        print(paquete.summary())

    return paquetes


def analizar_paquetes(paquetes):

    print("\n[+] ANALISIS DETALLADO DE PAQUETES")
    print("=" * 55)

    for paquete in paquetes:

        if paquete.haslayer(scapy.IP):

            ip_origen = paquete[scapy.IP].src
            ip_destino = paquete[scapy.IP].dst

            if paquete.haslayer(scapy.TCP):

                protocolo = "TCP"
                puerto_origen = paquete[scapy.TCP].sport
                puerto_destino = paquete[scapy.TCP].dport
                servicio = identificar_servicio(protocolo, puerto_destino)
                if servicio == "PUERTO NO CLASIFICADO":
                    servicio = identificar_servicio(protocolo, puerto_origen)


            elif paquete.haslayer(scapy.UDP):

                protocolo = "UDP"
                puerto_origen = paquete[scapy.UDP].sport
                puerto_destino = paquete[scapy.UDP].dport
                servicio = identificar_servicio(protocolo, puerto_destino)
                if servicio == "PUERTO NO CLASIFICADO":
                    servicio = identificar_servicio(protocolo, puerto_origen)

            else:

                protocolo = "OTRO"
                puerto_origen = "N/A"
                puerto_destino = "N/A"

            for ubicacion, puerto in [
                ("ORIGEN", puerto_origen),
                ("DESTINO", puerto_destino)
            ]:

                if isinstance(puerto, int):

                    alerta = detectar_puertos_sensibles(puerto)

                    if alerta:
                        print(
                            f"[ALERTA] Puerto sensible {ubicacion}: "
                            f"{puerto} | {alerta}"
                        )


            print(f"\nIP origen: {ip_origen}")
            print(f"IP destino: {ip_destino}")
            print(f"Protocolo: {protocolo}")
            print(f"Puerto origen: {puerto_origen}")
            print(f"Puerto destino: {puerto_destino}")
            print(f"Servicio identificado: {servicio}")
            print("-" * 40)


def detectar_puertos_sensibles(puerto):

    puertos_sensibles = {
        22: "SSH - Acceso remoto",
        23: "TELNET - Protocolo sin cifrado",
        445: "SMB - Comparticion de archivos",
        3389: "RDP - Escritorio remoto"
    }

    if puerto in puertos_sensibles:
        return puertos_sensibles[puerto]

    return None

def generar_estadisticas(paquetes):

    total = len(paquetes)

    tcp = 0
    udp = 0
    ipv4 = 0
    https = 0
    dns = 0
    otros = 0

    for paquete in paquetes:

        if paquete.haslayer(scapy.IP):

            ipv4 += 1

            if paquete.haslayer(scapy.TCP):

                tcp += 1

                puerto_origen = paquete[scapy.TCP].sport
                puerto_destino = paquete[scapy.TCP].dport

                if 443 in (puerto_origen, puerto_destino):
                    https += 1
                else:
                    otros += 1

            elif paquete.haslayer(scapy.UDP):

                udp += 1

                puerto_origen = paquete[scapy.UDP].sport
                puerto_destino = paquete[scapy.UDP].dport

                if 53 in (puerto_origen, puerto_destino):
                    dns += 1
                else:
                    otros += 1

            else:
                otros += 1

    print("\n[+] RESUMEN ESTADISTICO DE TRAFICO")
    print("=" * 55)

    print(f"Total de paquetes: {total}")
    print(f"Paquetes IPv4: {ipv4}")
    print(f"Paquetes TCP: {tcp}")
    print(f"Paquetes UDP: {udp}")
    print(f"Comunicaciones HTTPS: {https}")
    print(f"Comunicaciones DNS: {dns}")
    print(f"Otros servicios: {otros}")


def probar_puertos_sensibles():

    print("\n[+] PRUEBA CONTROLADA DE PUERTOS SENSIBLES")

    paquete_prueba = (
        scapy.IP(src="192.168.1.50", dst="192.168.1.100") /
        scapy.TCP(sport=51515, dport=3389)
    )

    analizar_paquetes([paquete_prueba])


def generar_alertas_seguridad(paquetes):

    print("\n[+] ALERTAS DE SEGURIDAD")
    print("=" * 55)

    total_alertas = 0

    for paquete in paquetes:

        if paquete.haslayer(scapy.TCP):

            puerto_origen = paquete[scapy.TCP].sport
            puerto_destino = paquete[scapy.TCP].dport

            for ubicacion, puerto in [
                ("ORIGEN", puerto_origen),
                ("DESTINO", puerto_destino)
            ]:

                alerta = detectar_puertos_sensibles(puerto)

                if alerta:

                    print(
                        f"[ALERTA] Puerto {ubicacion}: "
                        f"{puerto} | {alerta}"
                    )

                    total_alertas += 1

    print("-" * 55)
    print(f"Total de alertas detectadas: {total_alertas}")


def generar_informe(paquetes):

    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    total = len(paquetes)
    tcp = 0
    udp = 0
    ipv4 = 0
    alertas = []

    for paquete in paquetes:

        if paquete.haslayer(scapy.IP):
            ipv4 += 1

        if paquete.haslayer(scapy.TCP):

            tcp += 1

            for puerto in [
                paquete[scapy.TCP].sport,
                paquete[scapy.TCP].dport
            ]:

                resultado = detectar_puertos_sensibles(puerto)

                if resultado:
                    alertas.append(
                        f"Puerto sensible {puerto}: {resultado}"
                    )

        elif paquete.haslayer(scapy.UDP):
            udp += 1

    with open("informe_trafico.txt", "w", encoding="utf-8") as archivo:

        archivo.write("INFORME DE ANALISIS DE TRAFICO DE RED\n")
        archivo.write("=" * 55 + "\n\n")

        archivo.write(f"Fecha del analisis: {fecha}\n\n")

        archivo.write("RESUMEN ESTADISTICO\n")
        archivo.write(f"Total de paquetes: {total}\n")
        archivo.write(f"Paquetes IPv4: {ipv4}\n")
        archivo.write(f"Paquetes TCP: {tcp}\n")
        archivo.write(f"Paquetes UDP: {udp}\n\n")

        archivo.write("ALERTAS DE SEGURIDAD\n")

        if alertas:
            for alerta in alertas:
                archivo.write(f"[ALERTA] {alerta}\n")
        else:
            archivo.write("No se detectaron puertos sensibles.\n")

    print("\n[+] Informe generado: informe_trafico.txt")


if __name__ == "__main__":

    mostrar_encabezado()
    listar_interfaces()
    paquetes = capturar_paquetes()
    analizar_paquetes(paquetes)
    generar_estadisticas(paquetes)
    generar_alertas_seguridad(paquetes)
    generar_informe(paquetes) 
    probar_puertos_sensibles()

