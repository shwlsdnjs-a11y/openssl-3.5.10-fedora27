# OpenSSL 3.5.10 for Fedora 27 x86_64

This repository contains the Fedora 27 x86_64 binary RPMs and the complete source RPM. The split SRPM parts are excluded.

Use `SHA256SUMS.txt` to verify the RPM and SRPM files.

## Python 3.6.15 linked to OpenSSL 3.5.10

`python3-3.6.15-ossl3/` contains replacement `python3` RPMs for Fedora 27 whose `ssl`/`hashlib`
use OpenSSL 3.5.10. See [python3-3.6.15-ossl3/README.md](python3-3.6.15-ossl3/README.md).

## OpenSSH 10.6p2 linked to OpenSSL 3.5.10

`openssh-10.6p2-fc27/` contains `openssh`, `openssh-clients` and `openssh-server` 10.6p2-3 for Fedora 27.
Release 3 compiles in `XAuthLocation /usr/bin/xauth`, so X11 forwarding works; it keeps release 2's `KillMode=process`
(restarting sshd no longer drops open SSH sessions).
See [openssh-10.6p2-fc27/README.md](openssh-10.6p2-fc27/README.md).

## Bouncy Castle 1.87 (Java)

`bouncycastle-1.87/` contains the unmodified, signed `bcprov`, `bctls` and `bcutil` 1.87 jars (`jdk18on`, Java 8+)
for hybrid post-quantum TLS (`X25519MLKEM768`). See [bouncycastle-1.87/README.md](bouncycastle-1.87/README.md).
