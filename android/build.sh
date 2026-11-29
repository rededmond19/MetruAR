#!/usr/bin/env bash
# Construiește android/build/ColoniaDacica.apk fără Gradle, doar cu uneltele din Android SDK.
# Cerințe: ANDROID_HOME (build-tools + o platformă), JDK 11+, zip.
# Semnare: KEYSTORE_B64 + KS_PASS (alias "colonia") dacă sunt definite; altfel cheie temporară.
set -euo pipefail
cd "$(dirname "$0")"

SDK="${ANDROID_HOME:-${ANDROID_SDK_ROOT:-}}"
[ -n "$SDK" ] || { echo "ANDROID_HOME nu este definit" >&2; exit 1; }
BT="$(ls -d "$SDK"/build-tools/* | sort -V | tail -1)"
if [ -f "$SDK/platforms/android-34/android.jar" ]; then
  PLAT="$SDK/platforms/android-34/android.jar"
else
  PLAT="$(ls -d "$SDK"/platforms/android-* | sort -V | tail -1)/android.jar"
fi
VC="${VERSION_CODE:-1}"
VN="${VERSION_NAME:-1.0}"
echo "build-tools: $BT"; echo "platform: $PLAT"; echo "version: $VN ($VC)"

rm -rf build
mkdir -p build/assets build/classes build/dex build/gen
python3 ../tools/make_manifest.py
cp -r ../game build/assets/game

"$BT/aapt2" compile --dir res -o build/res.zip
"$BT/aapt2" link -o build/base.apk -I "$PLAT" --manifest AndroidManifest.xml \
  -A build/assets --java build/gen \
  --min-sdk-version 24 --target-sdk-version 34 \
  --version-code "$VC" --version-name "$VN" build/res.zip

javac --release 11 -Xlint:-options -cp "$PLAT" -d build/classes \
  $(find src build/gen -name '*.java')
"$BT/d8" --release --min-api 24 --lib "$PLAT" --output build/dex \
  $(find build/classes -name '*.class')
(cd build/dex && zip -q -j ../base.apk classes.dex)

"$BT/zipalign" -f -p 4 build/base.apk build/aligned.apk

KS=build/release.jks
if [ -n "${KEYSTORE_B64:-}" ] && [ -n "${KS_PASS:-}" ]; then
  echo "$KEYSTORE_B64" | base64 -d > "$KS"
  PASS="$KS_PASS"
else
  echo "ATENȚIE: fără KEYSTORE_B64/KS_PASS — semnez cu o cheie temporară." >&2
  PASS=temporar
  keytool -genkeypair -keystore "$KS" -storepass "$PASS" -keypass "$PASS" -alias colonia \
    -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=Colonia Dacica" >/dev/null 2>&1
fi
"$BT/apksigner" sign --ks "$KS" --ks-key-alias colonia \
  --ks-pass "pass:$PASS" --key-pass "pass:$PASS" \
  --out build/ColoniaDacica.apk build/aligned.apk
rm -f "$KS"
"$BT/apksigner" verify --print-certs build/ColoniaDacica.apk | head -3
ls -la build/ColoniaDacica.apk
