
import pyads

AMS_NET_ID = "192.168.100.21.1.1"
IO_PORT = 11
INDEX_GROUP = 0x03040010

SENSOR_ENTRY_OFFSET = 0xC0000138
SENSOR_EXIT_OFFSET = 0xC0000139

plc_io = pyads.Connection(
    AMS_NET_ID,
    IO_PORT,
    ip_address="127.0.0.1"
)

try:
    plc_io.open()
    print("ADS I/O connection successful!")
    # Write TRUE to EL1008 Channel 1
    plc_io.write(
    INDEX_GROUP,
    SENSOR_ENTRY_OFFSET,
    True,
    pyads.PLCTYPE_BOOL
)

    entry = plc_io.read(
    INDEX_GROUP,
    SENSOR_ENTRY_OFFSET,
    pyads.PLCTYPE_BOOL
)

    # Write TRUE to EL1008 Channel 2
    plc_io.write(
        INDEX_GROUP,
        SENSOR_EXIT_OFFSET,
        True,
        pyads.PLCTYPE_BOOL
    )

    exit_sensor = plc_io.read(
        INDEX_GROUP,
        SENSOR_EXIT_OFFSET,
        pyads.PLCTYPE_BOOL
    )

    print("EL1008 Channel 2 after write:", exit_sensor)

    print("EL1008 Channel 1 after write:", entry)

finally:
    if plc_io.is_open:
        plc_io.close()
