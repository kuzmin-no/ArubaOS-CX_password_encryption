# ArubaOS-CX config decryptor

This script decrypts an ArubaOS‑CX configuration file using the built‑in *default key*, which is hardcoded into the ArubaOS‑CX firmware.

It requires the **cryptography** library:
```
pip install cryptography
```

Provide the input configuration file from the switch and specify an output file for the decrypted result.
```
usage: decrypt_ArubaOS-CX_with_default_key.py [-h] input_file output_file

ArubaOS-CX config decryptor

positional arguments:
  input_file   Path to the input file
  output_file  Path to save the modified file

options:
  -h, --help   show this help message and exit
```