# Usage
## Python interface

- Read 16M-bit chip with page size of 2048:
```
python dump.py COM13 2048 1FFFFF
```

## Serial Interface

- Set Pico to BOOTSEL mode:
```
bootrom\r\n
```

- Set sector (or page) read size to 1024 bytes:
```
1024s\r\n
```

- Read [read size] bytes from chip at address 0xE0A0:
```
E0A0h\r\n
```
**NOTE: Letters must be uppercase**

- JEDEC ID:
```
jedec\r\n
```