
import pyads
import psycopg
import time
from contextlib import ExitStack

AMS_NET_ID = "192.168.100.21.1.1"
AMS_PORT = 851

DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "conveyor_db",
    "user": "postgres",
    "password": "!Gurkovo1"
}

try:
    with ExitStack() as stack:
        plc = pyads.Connection(
            AMS_NET_ID,
            AMS_PORT,
            ip_address="127.0.0.1"
        )
        plc.open()
        stack.callback(plc.close)

        db = psycopg.connect(**DB_CONFIG)
        stack.callback(db.close)

        print("PLC connected")
        print("PostgreSQL connected")
        print("Saving data every 5 seconds...")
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
            sensor_entry = plc.read_by_name(
                "GVL_IO.SensorEntry", pyads.PLCTYPE_BOOL
            )
            sensor_exit = plc.read_by_name(
                "GVL_IO.SensorExit", pyads.PLCTYPE_BOOL
            )

            with db.cursor() as cur:
                cur.execute("""
                    INSERT INTO conveyor_logs
                    (counter, motor, mode, fault,
                     sensor_entry, sensor_exit)
                    VALUES (%s, %s, %s, %s, %s, %s)
                """, (
                    counter, motor, mode, fault,
                    sensor_entry, sensor_exit
                ))

            db.commit()

            print(
                f"Saved | Counter: {counter} | "
                f"Motor: {motor} | Mode: {mode} | "
                f"Fault: {fault}"
            )

            time.sleep(0.5)

except KeyboardInterrupt:
    print("\nMonitoring stopped.")

except Exception as e:
    print(f"\nError: {e}")

finally:
    print("Application stopped.")
