from pathlib import Path

data = bytearray(Path("./message.txt.gpg").read_bytes())
for value in data:
    print(value)

data[-5] ^= 0x01
Path("tampered.gpg").write_bytes(data)
