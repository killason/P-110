import serial
import serial.tools.list_ports


class SerialManager:

    def __init__(self):

        self.port = None

    def get_ports(self):

        return [
            port.device
            for port in serial.tools.list_ports.comports()
        ]

    def open(
            self,
            port_name: str,
            baudrate: int
    ) -> bool:

        try:

            self.port = serial.Serial(
                port=port_name,
                baudrate=baudrate,
                timeout=1
            )

            return True

        except Exception:

            return False

    def close(self):

        if self.port and self.port.is_open:

            self.port.close()

    def is_open(self):

        return (
            self.port is not None
            and
            self.port.is_open
        )

    def send(self, data: bytes):

        if self.is_open():

            self.port.write(data)

    def receive(self) -> bytes:

        if self.is_open():

            return self.port.readline()

        return b""