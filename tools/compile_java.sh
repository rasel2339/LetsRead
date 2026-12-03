#!/bin/sh
# Turns android/java/*.java into smali in android/smali (run after changing the Java files).
# Uses small stand-ins for the Android classes (android/java-stubs) and the dx/baksmali tools from dex2jar.
set -e
ROOT=$(cd "$(dirname "$0")/.." && pwd); T=$ROOT/tools/bin; W=$(mktemp -d)
[ -d "$T/dex-tools-v2.4" ] || { mkdir -p "$T"; curl -sSL -o "$T/d2j.zip" https://github.com/pxb1988/dex2jar/releases/download/v2.4/dex-tools-v2.4.zip; (cd "$T" && unzip -q d2j.zip); }
mkdir -p "$W/ls/com/rasel/letsread" "$W/cls" "$W/only"
printf 'package com.rasel.letsread; public class LinkClient extends android.webkit.WebViewClient { public LinkClient(android.app.Activity a){} }\n' > "$W/ls/com/rasel/letsread/LinkClient.java"
javac --release 8 -nowarn -d "$W/cls" "$W/ls/com/rasel/letsread/LinkClient.java" $(find "$ROOT/android/java-stubs" -name '*.java') "$ROOT"/android/java/com/rasel/letsread/*.java
(cd "$W/cls" && for c in com/rasel/letsread/*.class; do case "$c" in *LinkClient*) ;; *) mkdir -p "$W/only/$(dirname $c)"; cp "$c" "$W/only/$c";; esac; done)
(cd "$W/only" && java -jar "$T/dex-tools-v2.4/lib/dx-30.0.2.jar" --dex --min-sdk-version=24 --output="$W/classes.dex" .)
sh "$T/dex-tools-v2.4/d2j-dex2smali.sh" "$W/classes.dex" -o "$W/smali"
# dex2jar writes const/high16 with the value already shifted; apktool wants the full value
perl -pi -e 's/const\/high16 (v\d+), (-?\d+)$/sprintf("const %s, 0x%x", $1, ($2<<16) & 0xffffffff)/e' "$W"/smali/com/rasel/letsread/*.smali
cp "$W"/smali/com/rasel/letsread/*.smali "$ROOT/android/smali/com/rasel/letsread/"
echo "updated android/smali from android/java"
