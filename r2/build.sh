set -euo pipefail
sudo apt-get update -qq
sudo apt-get install -y -qq libsmali-java >/dev/null
unzip -qo base.zip -d work
python3 patch/apply.py
unzip -qo work/serwer/web/ochrona-cywilna.apk -d decoded
python3 r2/prepare.py
python3 r2/ui.py
node --check work/serwer/web/app.js
python3 make.py
mkdir -p out
cp Sokol-OC-12V-*.html out/
node --check decoded/assets/tel.js
node --test r2/test.js tests/report.js
bt=$(find "$ANDROID_HOME/build-tools" -mindepth 1 -maxdepth 1 -type d|sort -V|tail -1)
jarfile=$(find "$ANDROID_HOME/platforms" -name android.jar|sort -V|tail -1)
mkdir -p classes dex out
javac -source 8 -target 8 -classpath "$jarfile" -d classes work/android/Rdzen.java r2/Vault.java
"$bt/d8" --min-api 26 --lib "$jarfile" --output dex $(find classes -name '*.class')
baksmali d decoded/classes.dex -o all
baksmali d dex/classes.dex -o new
pkg=org/konradszewcctvg/oc
ls all/$pkg
rm all/$pkg/Rdzen*.smali
cp new/$pkg/*.smali all/$pkg/
python3 r2/abi.py
smali a all -o decoded/classes.dex
(cd decoded && zip -0 -q -r ../unsigned2.apk AndroidManifest.xml classes.dex resources.arsc res assets)
"$bt/zipalign" -f 4 unsigned2.apk aligned.apk
export SIGNPASS=$(openssl rand -hex 24)
keytool -genkeypair -keystore test.p12 -alias test -storepass:env SIGNPASS -keyalg RSA -keysize 3072 -validity 365 -dname "CN=CCTVG OC12V R3 TEST"
apk=work/serwer/web/ochrona-cywilna.apk
"$bt/apksigner" sign --ks test.p12 --ks-pass env:SIGNPASS --out "$apk" aligned.apk
"$bt/apksigner" verify --verbose "$apk"
"$bt/aapt" dump badging "$apk" >meta
head -15 meta
grep -q "name='org.konradszewcctvg.oc.test12' versionCode='12003'" meta
rm -f "$apk.idsig"
cp "$apk" out/Sokol-OC-12V-R3-TEST.apk
sed -i "s/12V-RC1/12V-R3-TEST/g" work/instalator/installer-test.go
cp patch/*.txt work/instalator/
cp patch/*.txt out/
sed -i 's/12V-RC1/12V-R3-TEST/g' work/serwer/main.go work/instalator/installer-test.go
(cd work/serwer && gofmt -w phones.go local.go && go test -mod=vendor .)
for arch in 386 amd64; do
  bits=x86
  if [[ $arch == amd64 ]]; then bits=x64; fi
  export GOOS=windows GOARCH=$arch CGO_ENABLED=0
  (cd work/serwer && go build -mod=vendor -trimpath -ldflags="-s -w -H=windowsgui" -o ../instalator/Sokol-Ochrona-Cywilna.exe .)
  (cd work/instalator && go build -trimpath -ldflags="-s -w" -o "../../out/Sokol-OC-12V-R3-Setup-$bits-TEST.exe" installer-test.go)
  file work/instalator/*.exe out/*"$bits"*.exe
done
(cd out && sha256sum *.exe *.apk > SHA256SUMS.txt)
