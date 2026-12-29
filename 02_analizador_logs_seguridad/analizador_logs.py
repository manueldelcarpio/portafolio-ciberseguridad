# ==========================================
# PROYECTO 02: ANALIZADOR DE LOGS DE SEGURIDAD
# ==========================================

def mostrar_encabezado():

    print("=" * 55)
    print("       ANALIZADOR DE LOGS DE SEGURIDAD")
    print("=" * 55)


def leer_logs():

    print("\n[+] LECTURA DE LOGS DE SEGURIDAD")
    print("=" * 55)

    with open("logs_seguridad.txt", "r", encoding="utf-8") as archivo:

        registros = archivo.readlines()

    print(f"Total de registros encontrados: {len(registros)}")

    for registro in registros:
        print(registro.strip())


def detectar_intentos_fallidos():

    print("\n[+] DETECCION DE INTENTOS FALLIDOS")
    print("=" * 55)

    with open("logs_seguridad.txt", "r", encoding="utf-8") as archivo:

        for registro in archivo:

            if "LOGIN_FAILED" in registro:

                print(f"[ALERTA] {registro.strip()}")


def contar_intentos_por_ip():

    print("\n[+] ANALISIS DE INTENTOS POR IP")
    print("=" * 55)

    intentos_ip = {}

    with open("logs_seguridad.txt", "r", encoding="utf-8") as archivo:

        for registro in archivo:

            if "LOGIN_FAILED" in registro:

                partes = registro.split("|")
                if len(partes) < 5 or "IP:" not in partes[3]:
                    print(f"[ADVERTENCIA] Registro mal formado: {registro.strip()}")
                    continue

                ip = partes[3].replace("IP:", "").strip()

                if ip in intentos_ip:
                    intentos_ip[ip] += 1
                else:
                    intentos_ip[ip] = 1

    for ip, cantidad in intentos_ip.items():

        print(f"IP: {ip} | Intentos fallidos: {cantidad}")

        if cantidad >= 3:
             
             print(f"[ALERTA ALTA] Posible fuerza bruta desde {ip}")

        else:
            print(f"[OBSERVACION] Actividad que requiere seguimiento: {ip}")


def detectar_cuentas_bloqueadas():

    print("\n[+] DETECCION DE CUENTAS BLOQUEADAS")
    print("=" * 55)

    with open("logs_seguridad.txt", "r", encoding="utf-8") as archivo:

        for registro in archivo:

            if "ACCOUNT_LOCKED" in registro:

                print(f"[ALERTA] Cuenta bloqueada: {registro.strip()}")


def generar_resumen():

    print("\n[+] RESUMEN EJECUTIVO")
    print("=" * 55)

    total = 0
    fallidos = 0
    bloqueos = 0

    with open("logs_seguridad.txt", "r", encoding="utf-8") as archivo:

        for registro in archivo:

            total += 1

            if "LOGIN_FAILED" in registro:
                fallidos += 1

            if "ACCOUNT_LOCKED" in registro:
                bloqueos += 1

    print(f"Total de registros: {total}")
    print(f"Intentos fallidos: {fallidos}")
    print(f"Cuentas bloqueadas: {bloqueos}")

    return total, fallidos, bloqueos


def generar_informe(total, fallidos, bloqueos):

    with open("informe_logs.txt", "w", encoding="utf-8") as archivo:

        archivo.write("INFORME DE ANALISIS DE LOGS DE SEGURIDAD\n")
        archivo.write("=" * 55 + "\n\n")

        archivo.write("Proyecto 02 - Analizador de Logs\n")
        archivo.write(f"Total de registros: {total}\n")
        archivo.write(f"Intentos fallidos: {fallidos}\n")
        archivo.write(f"Cuentas bloqueadas: {bloqueos}\n")

    print("\n[+] Informe generado: informe_logs.txt")


if __name__ == "__main__":

    mostrar_encabezado()
    leer_logs()
    detectar_intentos_fallidos()
    contar_intentos_por_ip()
    detectar_cuentas_bloqueadas()

    total, fallidos, bloqueos = generar_resumen()

    generar_informe(total, fallidos, bloqueos)


