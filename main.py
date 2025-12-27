import asyncio
from mavsdk import System
import time

async def run():

    drone = System()
    await drone.connect(system_address="udp://:14540")

    status_text_task = asyncio.ensure_future(print_status_text(drone))

    print("Baglanti Bekleniyor..")
    async for state in drone.core.connection_state():
        if state.is_connected:
            print(f"-- drone a baglandi..!")
            break

    print("Gps Baglantisi ve Konum Bekleniyor..")
    async for health in drone.telemetry.health():
        if health.is_global_position_ok and health.is_home_position_ok:
            print("-- Konum Tahmini Tamam..")
            break

    print("-- Arm Oluyor..")
    await drone.action.arm()

    print("-- Kalkiyor..")
    await drone.action.takeoff()
    
    await asyncio.sleep(10)  
    print("5 sn Bekle..")
    for a in range(5):
        time.sleep(1)  
        a += 1
        print(f"{a}. saniye")

    time.sleep(5)  
    print("-- Iniyor.")
    await drone.action.land()

    status_text_task.cancel()


async def print_status_text(drone):
    try:
        async for status_text in drone.telemetry.status_text():
            print(f"Status: {status_text.type}: {status_text.text}")
    except asyncio.CancelledError:
        return


# Programın ana bloğu
if __name__ == "__main__":
    # Asyncio döngüsünü başlat ve `run` fonksiyonunu çalıştır
    asyncio.run(run())
