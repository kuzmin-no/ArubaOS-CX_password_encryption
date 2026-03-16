#!/usr/bin/env python3

import re
import sys
import base64
import argparse
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# pip install cryptography

def decrypt_aes_gcm(base64_data):
    data = base64.b64decode(base64_data)
    magic = data[:4]
    nonce = data[4:20]
    tag = data[20:36]
    ciphertext = data[40:]
    aesgcm = AESGCM(bytearray.fromhex('a76b5044acf8deadb794d785230911c2b41ce1bc51228a63ea426ef41226c510'))
    decrypted_data = aesgcm.decrypt(nonce, ciphertext + tag, magic)
    return decrypted_data.decode('utf-8')

def replace_ciphertext(input_file, output_file):
    pattern = re.compile(r"(ciphertext)\s+([A-Za-z0-9+/=]+)")

    with open(input_file, "r", encoding="utf-8") as infile, \
         open(output_file, "w", encoding="utf-8") as outfile:

        for line in infile:
            match = pattern.search(line)

            if match:
                base64_data = match.group(2)
                plaintext = decrypt_aes_gcm(base64_data)

                line = pattern.sub(f"{plaintext}", line)

            outfile.write(line)

def main():
    parser = argparse.ArgumentParser(description="ArubaOS-CX config decryptor")
    parser.add_argument("input_file", help="Path to the input file")
    parser.add_argument("output_file", help="Path to save the modified file")

    if len(sys.argv) == 1:
        parser.print_help(sys.stderr)
        sys.exit(0)

    args = parser.parse_args()
    replace_ciphertext(args.input_file, args.output_file)

if __name__ == '__main__':
    main()