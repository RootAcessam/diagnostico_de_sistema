import platform
import psutil
from datetime import datetime


def cabecalho():
    print("=" * 50)
    print("DIAGNÓSTICO DO SISTEMA")
    print("=" * 50)
    print("Data:", datetime.now().strftime("%d/%m/%Y %H:%M:%S"))
    print()


def sistema():
    print("INFORMAÇÕES DO SISTEMA")
    print("-" * 30)
    print("Sistema operacional:", platform.system())
    print("Versão:", platform.version())
    print("Arquitetura:", platform.machine())
    print("Processador:", platform.processor())
    print()


def cpu():
    print("CPU")
    print("-" * 30)

    uso = psutil.cpu_percent(interval=1)
    nucleos = psutil.cpu_count()

    print("Uso da CPU:", uso, "%")
    print("Núcleos:", nucleos)

    if uso > 80:
        print("⚠ Atenção: CPU com uso muito alto")
    elif uso > 50:
        print("CPU com uso moderado")
    else:
        print("CPU funcionando normalmente")

    print()


def memoria():
    print("MEMÓRIA RAM")
    print("-" * 30)

    mem = psutil.virtual_memory()

    total = round(mem.total / (1024**3), 2)
    usado = round(mem.used / (1024**3), 2)

    print("Total:", total, "GB")
    print("Usado:", usado, "GB")
    print("Uso:", mem.percent, "%")

    if mem.percent > 85:
        print("⚠ Atenção: memória quase cheia")
    elif mem.percent > 60:
        print("Uso moderado de memória")
    else:
        print("Memória dentro do normal")

    print()


def disco():
    print("DISCO")
    print("-" * 30)

    disk = psutil.disk_usage("/")

    total = round(disk.total / (1024**3), 2)
    usado = round(disk.used / (1024**3), 2)

    print("Total:", total, "GB")
    print("Usado:", usado, "GB")
    print("Uso:", disk.percent, "%")

    if disk.percent > 90:
        print("⚠ Disco quase cheio")
    elif disk.percent > 70:
        print("Uso moderado do disco")
    else:
        print("Espaço em disco saudável")

    print()


def main():
    cabecalho()
    sistema()
    cpu()
    memoria()
    disco()


if __name__ == "__main__":
    main()