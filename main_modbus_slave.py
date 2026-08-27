from pymodbus.server import StartTcpServer
from pymodbus.datastore import (
	ModbusDeviceContext,
	ModbusSequentialDataBlock,
	ModbusServerContext,
)

store = ModbusSequentialDataBlock(1, [1]*100)  # Create a data block with 100 registers initialized to 0
device = ModbusDeviceContext(hr=store)
context = ModbusServerContext(devices={1: device}, single=False)

StartTcpServer(context, address=("127.0.0.1", 5020))