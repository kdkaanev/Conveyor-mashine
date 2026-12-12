import pyads
import time
from datetime import datetime

plc = pyads.Connection(
    "192.168.100.21.1.1",
    851,
    ip_address="127.0.0.1"
)

try:
    plc.open()
    print("Connected to TwinCAT PLC")
    print("Monitoring conveyor counter...")
    print("Press CTRL+C to stop\n")

    while True:
        counter = plc.read_by_name(
        "GVL_IO.Counter", pyads.PLCTYPE_UDINT
    )

        motor = plc.read_by_name(
        "GVL_IO.Motor", pyads.PLCTYPE_BOOL
    )

        mode = plc.read_by_name(
        "GVL_IO.ModeText", pyads.PLCTYPE_STRING
    )

        fault = plc.read_by_name(
        "GVL_IO.FaultText", pyads.PLCTYPE_STRING
    )

        timestamp = datetime.now().strftime("%H:%M:%S")
        motor_status = "ON" if motor else "OFF"

        print(
        f"\r[{timestamp}] {mode} | MOTOR: {motor_status} "
        f"| COUNTER: {counter} | FAULT: {fault}",
        end="",
        flush=True
    )

        time.sleep(0.5)

except KeyboardInterrupt:
    print("\nMonitoring stopped.")

finally:
    if plc.is_open:
        plc.close()
        print("ADS connection closed.")
