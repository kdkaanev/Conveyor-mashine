
import pyads
import time

plc = pyads.Connection(
    "192.168.100.21.1.1",
    851,
    ip_address="127.0.0.1"
)

def pulse_sensor(name, duration=0.3):
    plc.write_by_name(name, True, pyads.PLCTYPE_BOOL)
    print(f"{name}: ON")

    time.sleep(duration)

    plc.write_by_name(name, False, pyads.PLCTYPE_BOOL)
    print(f"{name}: OFF")


try:
    plc.open()
    print("Connected to TwinCAT PLC")
    print("Starting part simulation...\n")

    while True:
        input("Press ENTER to simulate a new part...")
        for i in range(100):
            # Детайлът влиза
                pulse_sensor("GVL_IO.SensorEntry")
            
                # Време за придвижване на детайла
                time.sleep(2)
            
                # Детайлът излиза
                pulse_sensor("GVL_IO.SensorExit")
            
                print("Part simulation completed.\n")
        

except KeyboardInterrupt:
    print("\nSimulation stopped.")

finally:
    if plc.is_open:
        # Осигуряваме изключено състояние при спиране
        plc.write_by_name(
            "GVL_IO.SensorEntry", False, pyads.PLCTYPE_BOOL
        )
        plc.write_by_name(
            "GVL_IO.SensorExit", False, pyads.PLCTYPE_BOOL
        )
        plc.close()

    print("ADS connection closed.")
