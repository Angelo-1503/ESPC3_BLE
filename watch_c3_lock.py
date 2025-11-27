import asyncio
from bleak import BleakScanner
import os
import subprocess
import sys
import threading

DEVICE_NAME = "WatchC3"

WARN_TIME = 2   # segundos sem ver o BLE → dispara notificação
LOCK_TIME = 8   # bloqueia depois

last_seen = None
warn_sent = False


def send_notification():
    """Executa notify.py em uma thread separada usando pythonw.exe (sem abrir cmd)."""
    def _notify():
        pythonw = os.path.join(sys.exec_prefix, "pythonw.exe")
        subprocess.Popen(
            [pythonw, "notify.py"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            stdin=subprocess.DEVNULL
        )

    threading.Thread(target=_notify, daemon=True).start()


def lock_windows():
    os.system("rundll32.exe user32.dll,LockWorkStation")


async def scan_loop():
    global last_seen, warn_sent

    print("🔍 Monitorando presença do WatchC3...\n")

    while True:
        devices = await BleakScanner.discover()
        detected = any(d.name == DEVICE_NAME for d in devices)

        if detected:
            last_seen = asyncio.get_event_loop().time()
            warn_sent = False
            print("🟢 Detectado")

        else:
            if last_seen:
                elapsed = asyncio.get_event_loop().time() - last_seen
                print(f"🔴 NÃO detectado há {elapsed:.1f}s")

                if elapsed > WARN_TIME and not warn_sent:
                    warn_sent = True
                    print("⚠ Enviando notificação de aviso...")
                    send_notification()

                if elapsed > LOCK_TIME:
                    print("🔒 Bloqueando o computador...")
                    lock_windows()

        await asyncio.sleep(1)


if __name__ == "__main__":
    asyncio.run(scan_loop())