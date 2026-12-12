"""Keystore Tool CLI: your Ethereum keystore, offline.

decrypt: password -> private key (printed once).
create:  private key + password -> keystore JSON.
inspect: show KDF/cipher parameters without password.
"""
import argparse
import getpass
import json
import sys

from keystore_tool.keystore import (decrypt_keystore,
                                    encrypt_keystore)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="keystore-tool")
    sub = parser.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("decrypt")
    d.add_argument("file")
    c = sub.add_parser("create")
    c.add_argument("-o", "--output", required=True)
    c.add_argument("--kdf", choices=["scrypt", "pbkdf2"],
                   default="scrypt")
    i = sub.add_parser("inspect")
    i.add_argument("file")
    args = parser.parse_args(argv)

    if args.cmd == "create":
        key_hex = getpass.getpass(
            "Private key (hex, hidden): ").strip()
        if key_hex.startswith("0x"):
            key_hex = key_hex[2:]
        try:
            private_key = bytes.fromhex(key_hex)
            assert len(private_key) == 32
        except (ValueError, AssertionError):
            print("private key must be 32 bytes hex",
                  file=sys.stderr)
            return 1
        password = getpass.getpass("Password: ")
        if password != getpass.getpass("Confirm: "):
            print("passwords do not match", file=sys.stderr)
            return 1
        keystore = encrypt_keystore(private_key, password,
                                    args.kdf)
        with open(args.output, "w") as f:
            json.dump(keystore, f, indent=2)
        print(f"wrote {args.output}")
        return 0

    with open(args.file) as f:
        keystore = json.load(f)
    crypto = keystore.get("crypto") or keystore.get("Crypto")
    if crypto is None:
        print("not a keystore file", file=sys.stderr)
        return 1
    if args.cmd == "inspect":
        print(f"version  {keystore.get('version')}")
        print(f"cipher   {crypto['cipher']}")
        print(f"kdf      {crypto['kdf']} "
              f"{crypto['kdfparams']}")
        if keystore.get("address"):
            print(f"address  0x{keystore['address']}")
        return 0
    keystore["crypto"] = crypto
    password = getpass.getpass("Password: ")
    try:
        private_key = decrypt_keystore(keystore, password)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print("0x" + private_key.hex())
    print("That is your private key. Anyone who sees it "
          "owns the funds.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
