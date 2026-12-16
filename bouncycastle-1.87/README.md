# Bouncy Castle 1.87 (jdk18on)

Unmodified Bouncy Castle 1.87 jars for Java 8+ (`jdk18on` = Java 1.8 and later), as published by the Legion of the Bouncy Castle.
Intended for adding post-quantum hybrid TLS (`X25519MLKEM768`) to a Java 8 client.

| File | Contents |
|------|----------|
| `bcprov-jdk18on-1.87.jar` | JCA/JCE provider (`BC`), incl. ML-KEM |
| `bctls-jdk18on-1.87.jar`  | JSSE provider (`BCJSSE`), TLS 1.3 with hybrid key exchange |
| `bcutil-jdk18on-1.87.jar` | Utility classes required by `bctls` |

All three jars are signed by Bouncy Castle (`META-INF/BCRSA204.*`). Keep them signed and unrepacked:
the JCE only accepts a signed provider. Verify with `sha256sum -c SHA256SUMS.txt` and `jarsigner -verify <jar>`.

For a JNLP (Java Web Start) app, list each jar as a separate `<jar>` resource. Because they carry Bouncy Castle's
signature rather than the app's, put them in their own JNLP extension file if the launcher requires all jars in one
JNLP to share a signer.
