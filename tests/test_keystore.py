import sys
sys.path.insert(0, "src")
from keystore_tool._keccak import keccak256
from keystore_tool.keystore import (decrypt_keystore,
                                    encrypt_keystore)


def test_keccak_vector():
    assert keccak256(b"").hex().startswith("c5d24601")
    assert keccak256(b"").hex().endswith("d85a470")


def test_round_trip_both_kdfs():
    key = bytes(range(32))
    for kdf in ("scrypt", "pbkdf2"):
        ks = encrypt_keystore(key, "hunter2", kdf)
        assert decrypt_keystore(ks, "hunter2") == key
        try:
            decrypt_keystore(ks, "wrong")
            assert False
        except ValueError:
            pass


if __name__ == "__main__":
    import traceback
    failed = 0
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_") and callable(_fn):
            try:
                _fn()
                print(f"PASS {_name}")
            except Exception:
                failed += 1
                traceback.print_exc()
    raise SystemExit(1 if failed else 0)
