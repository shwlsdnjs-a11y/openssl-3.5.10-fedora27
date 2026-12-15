# OpenSSH 10.6p2 for Fedora 27 x86_64 (OpenSSL 3.5.10)

Release `10.6p2-3.fc27`: replaces `10.6p2-2.fc27`. Packages: `openssh`, `openssh-clients`, `openssh-server`.
`ssh`, `sshd` and `sshd-session` are linked against OpenSSL 3.5.10 (`libcrypto.so.3`) only.

## Changes from release 2

- Built with `--with-xauth=/usr/bin/xauth`. Without it the compiled-in default
  `XAuthLocation` was `/usr/X11R6/bin/xauth`, which does not exist on Fedora, so sshd
  could not run xauth and X11 forwarding failed (`$DISPLAY` empty after `ssh -X`).
  Fedora's xauth is `/usr/bin/xauth` (package `xorg-x11-xauth`, needed on the server).
- `sshd_config` is unchanged: upstream default `X11Forwarding no`. Set
  `X11Forwarding yes` in `/etc/ssh/sshd_config` (or a file in `sshd_config.d/`) to use X11 forwarding.

## Changes in release 2 (from release 1)

- `sshd.service` now has `KillMode=process` (and `ExecReload=/bin/kill -HUP $MAINPID`).
  Without it, systemd's default `KillMode=control-group` kills every `sshd-session`
  process when sshd is restarted. Since OpenSSH 9.8 each login runs in a separate
  `sshd-session` process in the sshd cgroup, so `systemctl restart sshd` dropped all
  open SSH sessions. With `KillMode=process` only the listener is restarted and
  existing sessions stay connected (same as the stock Fedora unit).
- `ssh-copy-id` and its man page are installed from `contrib/` (listed in `%files` but
  not installed by `make install`, so release 1 failed to package).
- debuginfo is disabled (`make install` strips the binaries, which left the debuginfo package empty).
- Built against the OpenSSL 3.5.10 devel tree instead of 3.5.9.

## Install / upgrade

    rpm -Uvh openssh-10.6p2-3.fc27.x86_64.rpm openssh-clients-10.6p2-3.fc27.x86_64.rpm openssh-server-10.6p2-3.fc27.x86_64.rpm
    systemctl daemon-reload
    systemctl restart sshd

Requires the OpenSSL 3.5.10 RPMs in the repository root (`libcrypto.so.3()(64bit)`, `openssl-libs >= 3.5.9`).

`daemon-reload` is needed so systemd picks up `KillMode=process` before the next restart.
If release 1 is running, the restart that loads the new unit can still drop sessions once;
after that, restarts keep sessions.

Verify:

    systemctl show sshd -p KillMode    # KillMode=process
    ssh -V                             # OpenSSH_10.6p2, OpenSSL 3.5.10 ...
    strings /usr/sbin/sshd | grep xauth   # /usr/bin/xauth

## Rebuild

`openssh-fc27.spec` expects the OpenSSL 3.5.10 libs/devel RPMs unpacked under `/opt/openssl-3.5.10`
(`usr/include`, `usr/lib64`):

    rpmbuild --rebuild --nodeps openssh-10.6p2-3.fc27.src.rpm

Use `SHA256SUMS.txt` in this directory to verify the files.
