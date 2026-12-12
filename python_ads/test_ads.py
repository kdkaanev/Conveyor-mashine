import pyads

AMS_NET_ID = "192.168.100.21.1.1"
AMS_PORT = 851

plc = pyads.Connection(
    AMS_NET_ID,
    AMS_PORT,
    ip_address="127.0.0.1"
)

try:
    plc.open()
    print("ADS connection successful!")
    print("PLC is connected:", plc.is_open)

finally:
    if plc.is_open:
        plc.close()
        print("ADS connection closed.")