import pyads

plc = pyads.Connection(
    "192.168.100.21.1.1",
    851,
    ip_address="127.0.0.1"
)

try:
    plc.open()

    counter = plc.read_by_name(
        "GVL_IO.Counter",
        pyads.PLCTYPE_UDINT
    )

    print("Conveyor counter:", counter)

finally:
    if plc.is_open:
        plc.close()