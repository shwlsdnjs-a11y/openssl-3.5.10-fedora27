# make install strips the binaries, so there is nothing for debuginfo
%global debug_package %{nil}

Name:           openssh
Version:        10.6p2
Release:        3.fc27
Summary:        OpenSSH secure shell client and server
License:        BSD-2-Clause
URL:            https://www.openssh.com/
Source0:        openssh-%{version}.tar.gz
Source1:        sshd.pam
BuildRequires:  gcc, make, groff, openssl-devel >= 3.5.9
BuildRequires:  zlib-devel, pam-devel, libselinux-devel
Requires:       openssh-clients = %{version}-%{release}
Requires:       openssh-server = %{version}-%{release}

%description
OpenSSH provides secure encrypted communications between systems.

%package clients
Summary:        OpenSSH client programs
Requires:       openssh = %{version}-%{release}
Requires:       openssl-libs >= 3.5.9

%description clients
The OpenSSH client programs provide secure remote login and file transfer.

%package server
Summary:        OpenSSH server daemon
Requires:       openssh = %{version}-%{release}
Requires:       openssl-libs >= 3.5.9
Requires(pre):  shadow-utils

%description server
The OpenSSH server daemon provides secure remote login services.

%prep
%setup -q

%build
export CPPFLAGS="-I/opt/openssl-3.5.10/usr/include"
export LDFLAGS="-L/opt/openssl-3.5.10/usr/lib64"
export LD_LIBRARY_PATH="/opt/openssl-3.5.10/usr/lib64"
./configure --prefix=%{_prefix} --sysconfdir=%{_sysconfdir}/ssh \
  --libexecdir=%{_libexecdir}/openssh --with-ssl-dir=/opt/openssl-3.5.10/usr \
  --with-zlib --with-pam --with-selinux --with-pid-dir=/run \
  --with-privsep-path=/var/empty/sshd --with-xauth=/usr/bin/xauth
make %{?_smp_mflags}

%install
rm -rf %{buildroot}
make install DESTDIR=%{buildroot}
install -m 0755 contrib/ssh-copy-id %{buildroot}%{_bindir}/ssh-copy-id
install -m 0644 contrib/ssh-copy-id.1 %{buildroot}%{_mandir}/man1/ssh-copy-id.1
install -d -m 0755 %{buildroot}%{_sysconfdir}/ssh/sshd_config.d
install -d -m 0711 %{buildroot}/var/empty/sshd
install -d -m 0755 %{buildroot}%{_sysconfdir}/pam.d
install -m 0644 %{SOURCE1} %{buildroot}%{_sysconfdir}/pam.d/sshd
install -d -m 0755 %{buildroot}%{_unitdir}
cat > %{buildroot}%{_unitdir}/sshd.service <<'EOF'
[Unit]
Description=OpenSSH server daemon
After=network.target
[Service]
Type=simple
ExecStartPre=/usr/sbin/sshd -t
ExecStart=/usr/sbin/sshd -D $OPTIONS
EnvironmentFile=-/etc/sysconfig/sshd
Restart=on-failure
KillMode=process
ExecReload=/bin/kill -HUP $MAINPID
[Install]
WantedBy=multi-user.target
EOF
install -d -m 0755 %{buildroot}%{_sysconfdir}/sysconfig
echo 'OPTIONS=""' > %{buildroot}%{_sysconfdir}/sysconfig/sshd

%pre server
getent group sshd >/dev/null || groupadd -r sshd
getent passwd sshd >/dev/null || useradd -r -g sshd -d /var/empty/sshd -s /sbin/nologin sshd

%post server
/usr/bin/ssh-keygen -A >/dev/null 2>&1 || :
/usr/bin/systemctl daemon-reload >/dev/null 2>&1 || :

%files
%{_bindir}/ssh-keygen
%config(noreplace) %{_sysconfdir}/ssh/moduli
%{_mandir}/man1/ssh-keygen.1*
%{_mandir}/man5/moduli.5*

%files clients
%config(noreplace) %{_sysconfdir}/ssh/ssh_config
%{_bindir}/ssh
%{_bindir}/scp
%{_bindir}/sftp
%{_bindir}/ssh-add
%{_bindir}/ssh-agent
%{_bindir}/ssh-copy-id
%{_bindir}/ssh-keyscan
%{_libexecdir}/openssh/ssh-*
%{_mandir}/man1/*
%{_mandir}/man5/ssh_config.5*

%files server
%config(noreplace) %{_sysconfdir}/ssh/sshd_config
%config(noreplace) %{_sysconfdir}/pam.d/sshd
%config(noreplace) %{_sysconfdir}/sysconfig/sshd
%dir %{_sysconfdir}/ssh/sshd_config.d
%dir /var/empty/sshd
%{_sbindir}/sshd
%{_libexecdir}/openssh/sftp-server
%{_libexecdir}/openssh/sshd-*
%{_unitdir}/sshd.service
%{_mandir}/man5/sshd_config.5*
%{_mandir}/man8/*

%changelog
* Tue Dec 15 2026 Builder <root@localhost> - 10.6p2-3.fc27
- Compile in XAuthLocation /usr/bin/xauth (--with-xauth); X11 forwarding
  failed because the default pointed to a nonexistent xauth path

* Thu Dec 10 2026 Builder <root@localhost> - 10.6p2-2.fc27
- sshd.service: KillMode=process, ExecReload
- Install contrib/ssh-copy-id; disable debuginfo; build against OpenSSL 3.5.10
