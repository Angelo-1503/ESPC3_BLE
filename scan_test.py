import asyncio
from bleak import BleakScanner

async def main():
    print("🔍 Escaneando...")

    while True:
        devices = await BleakScanner.discover(timeout=2.0)

        if not devices:
            print("❌ Nenhum dispositivo BLE encontrado (BLE parado?)")
        else:
            print(f"✨ {len(devices)} dispositivos encontrados:")
            for d in devices:
                print(" -", d.address, d.name)

        print("----------------------------")
        await asyncio.sleep(1)

asyncio.run(main())