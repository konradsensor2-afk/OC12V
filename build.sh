#!/usr/bin/env bash
set -euo pipefail
test "$(git hash-object base.zip)" = 815464f4fbf7fe243d1b4e788949753994b49f6d
mkdir -p out
unzip -qo base.zip -d work
python3 patch/apply.py
node --check work/serwer/web/app.js
node --check work/serwer/web/tel.js
node --test tests/*.js
bt=$(find "$ANDROID_HOME/build-tools" -mindepth 1 -maxdepth 1 -type d | sort -V |tail -1)
apk=work/serwer/web/ochrona-cywilna.apk
"$bt/zipalign" -f 4 unsigned.apk aligned.apk
export SIGNPASS=$(openssl rand -hex 24)
keytool -genkeypair -keystore test.p12 -alias test -storepass:env SIGNPASS -keyalg RSA -keysize 3072 -validity 365 -dname "CN=CCTVG OC12V TEST"
"$bt/apksigner" sign --ks test.p12 --ks-pass env:SIGNPASS --out "$apk" aligned.apk
"$bt/apksigner" verify --verbose "$apk"
rm -f "$apk.idsig"
cp "$apk" out/Sokol-OC-12V-TEST.apk
cp patch/*.txt work/instalator/
cp patch/*.txt out/
(cd work/serwer && go test -mod=vendor ./...)
for arch in 386 amd64; do
  bits=x86
  if [[ $arch == amd64 ]]; then bits=x64; fi
  export GOOS=windows GOARCH=$arch CGO_ENABLED=0
  (cd work/serwer && go build -mod=vendor -trimpath -ldflags="-s -w -H=windowsgui" -o ../instalator/Sokol-Ochrona-Cywilna.exe .)
  (cd work/instalator && go build -trimpath -ldflags="-s -w" -o "../../out/Sokol-OC-12V-Setup-$bits-TEST.exe" installer-test.go)
  file work/instalator/*.exe out/*"$bits"*.exe
done
(cd out && sha256sum *.exe *.apk > SHA256SUMS.txt)
