# Python 3.6.15 for Fedora 27 x86_64 (OpenSSL 3.5.10)

Drop-in replacement for the Fedora 27 `python3` packages (e.g. `python3-3.6.2-13.fc27`).
`_ssl` and `_hashlib` are linked against OpenSSL 3.5.10 (`libssl.so.3` / `libcrypto.so.3`) only;
nothing in these packages references `libssl.so.1.1`, so `openssl11-libs` can stay installed alongside.

- Base: Fedora 27 `python3-3.6.6-1.fc27` spec (same subpackages: python3, -libs, -devel, -tools, -tkinter, -test)
- Source: python.org `Python-3.6.15.tar.xz` (GPG-verified)
- Patches: the 60-patch set of Fedora rawhide `python3.6-3.6.15-60`
  (incl. 00361 OpenSSL 3 compatibility, 00489 OpenSSL 3.5.7+ fix, CVE backports through 2026);
  F27's 00189 rewheel patch is used instead of rpm-wheels.
  Patch 00358 (PyGC_Head 16-byte alignment) is NOT applied: it changes the C ABI
  (PyGC_Head 24 -> 32 bytes) and makes extensions/embedders built for stock F27 python3
  abort with "Fatal Python error: GC object already tracked". Release 2 keeps the stock
  3.6 ABI, so existing extensions and programs linked to libpython3.6m.so.1.0 need no rebuild.
- Built without PGO/LTO, test suite and the `-debug` subpackage (emulated build)
- Requires the OpenSSL 3.5.10 RPMs in the repository root (`libssl.so.3()(64bit)`)
  and `gdbm >= 1.13` (Fedora 27 updates)

Install / upgrade:

    rpm -Uvh python3-3.6.15-2.ossl3.fc27.x86_64.rpm python3-libs-3.6.15-1.ossl3.fc27.x86_64.rpm
    # add python3-devel / -tools / -tkinter / -test if they are installed
    # remove python3-debug first if installed

Verify:

    python3 -c 'import ssl; print(ssl.OPENSSL_VERSION)'   # OpenSSL 3.5.10 ...

Rebuild: `rpmbuild --rebuild --define 'ossl3_root /opt/openssl-3.5.10' python3-3.6.15-2.ossl3.fc27.src.rpm`
(`ossl3_root` = tree with `usr/include` and `usr/lib64` of the OpenSSL 3.5.10 libs/devel RPMs).

Use `SHA256SUMS.txt` in this directory to verify the files.
