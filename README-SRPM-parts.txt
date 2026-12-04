OpenSSL 3.5.10 Fedora 27 x86_64 RPM 묶음

이 저장소에는 완전한 openssl-3.5.10-1.fc27.src.rpm 파일이 들어 있습니다. 이메일 첨부 크기 제한 때문에 만든 .partaa/.partab 분할 파일은 저장소에 올리지 않았습니다.

분할 조각이 필요한 경우 Desktop의 OpenSSL-3.5.10-Fedora27-x86_64 폴더에서 아래처럼 원본 SRPM으로 합칠 수 있습니다.

macOS/Linux:
cat openssl-3.5.10-1.fc27.src.rpm.part* > openssl-3.5.10-1.fc27.src.rpm
shasum -a 256 -c SHA256SUMS.txt

SHA256SUMS.txt에는 RPM/SRPM 파일들의 체크섬이 기록되어 있습니다.
