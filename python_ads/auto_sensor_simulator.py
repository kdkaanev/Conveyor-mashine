
import pyads
import time

# TwinCAT ADS configuration
AMS_NET_ID = "192.168.100.21.1.1"
IO_PORT = 11
INDEX_GROUP = 0x03040010

SENSOR_ENTRY_OFFSET = 0xC0000138
SENSOR_EXIT_OFFSET = 0xC0000139

# Timing configuration
SENSOR_TIME = 2.0
PART_INTERVAL = 1.0

plc = pyads.Connection(
    AMS_NET_ID,
    IO_PORT,
    ip_address="127.0.0.1"
)


def write_sensor(offset, value):
    plc.write(
        INDEX_GROUP,
        offset,
        value,
        pyads.PLCTYPE_BOOL
    )


def reset_sensors():
    write_sensor(SENSOR_ENTRY_OFFSET, False)
    write_sensor(SENSOR_EXIT_OFFSET, False)


try:
    plc.open()
    print("ADS I/O connected!")
    print("Automatic conveyor simulation started.")
    print("Press CTRL+C to stop.\n")

    reset_sensors()

    counter = 0

    while True:
        # Part enters the conveyor
        write_sensor(SENSOR_ENTRY_OFFSET, True)
        print("SensorEntry = TRUE")
        time.sleep(SENSOR_TIME)

        write_sensor(SENSOR_ENTRY_OFFSET, False)
        print("SensorEntry = FALSE")

        # Part reaches the exit
        write_sensor(SENSOR_EXIT_OFFSET, True)
        print("SensorExit = TRUE")
        time.sleep(SENSOR_TIME)

        write_sensor(SENSOR_EXIT_OFFSET, False)
        print("SensorExit = FALSE")

        counter += 1
        print(f"Parts processed: {counter}\n")

        time.sleep(PART_INTERVAL)

except KeyboardInterrupt:
    print("\nStopping simulation...")

except Exception as error:
    print("ADS error:", error)

finally:
    if plc.is_open:
        try:
            reset_sensors()
            print("Both sensors reset to FALSE.")
        except Exception as error:
            print("Could not reset sensors:", error)

        plc.close()

    print("Simulation stopped.")
