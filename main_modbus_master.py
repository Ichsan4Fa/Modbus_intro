from pymodbus.client import ModbusTcpClient

client = ModbusTcpClient("127.0.0.1", port=5020)
client.connect()

result = client.read_holding_registers(address=10, count=10, device_id=1)
print("Register 0: ", result.registers[0])

client.close()