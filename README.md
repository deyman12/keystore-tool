# Keystore Tool

Decrypt and create Ethereum Web3 Secret Storage keystore files, fully offline. AES-128-CTR and Keccak-256 implemented from spec; scrypt and PBKDF2 supported.

Standard library only. Offline. No dependencies.

## Install

```bash
pip install git+https://github.com/deyman12/keystore-tool.git
```

## Usage

```bash
keystore-tool inspect UTC--2026-01-01T00-00-00.000Z--abc...
keystore-tool decrypt UTC--2026-01-01T00-00-00.000Z--abc...
keystore-tool create -o my-keystore.json
```

## Notes

- Wrong passwords are caught by the keystore MAC before any key material is shown.
- Passwords and private keys are read with hidden input and never stored.
- This recovers your own keystore with your own password. It does not crack passwords.

## License

MIT
