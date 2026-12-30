#!/bin/sh
# Seed Native branding overlay on upstream Peanuts Native 0.2.3 (GPL-3.0-or-later,
# upstream igawa6/peanuts-native). Run from repo root before the Gradle build.
# Logos are Winih (Seed's own mascot), stored base64 because the push route is
# text-only; decoded here into the real resource paths.
set -eu
B=seed-branding
R=app/src/main/res
dec() { base64 -d "$B/$1.b64" > "$2"; }
for d in mdpi hdpi xhdpi xxhdpi xxxhdpi; do
  dec "ic_launcher-$d.png" "$R/mipmap-$d/ic_launcher.png"
  dec "ic_launcher-$d.png" "$R/mipmap-$d/ic_launcher_round.png"
done
mkdir -p "$R/drawable-xxxhdpi"
dec ic_launcher-adaptive-foreground-432.png "$R/drawable-xxxhdpi/ic_winih.png"
# Adaptive foreground + header badge + background tile all become Winih.
cat > "$R/drawable/ic_launcher_foreground.xml" <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item><inset android:drawable="@drawable/ic_winih" android:inset="6%" /></item>
</layer-list>
XML
cat > "$R/drawable/ic_launcher_monochrome.xml" <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item><inset android:drawable="@drawable/ic_winih" android:inset="6%" /></item>
</layer-list>
XML
for n in ic_peanut_happy ic_peanut; do
  cat > "$R/drawable/$n.xml" <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<bitmap xmlns:android="http://schemas.android.com/apk/res/android"
    android:src="@drawable/ic_winih" android:gravity="center" />
XML
done
# Emerald/cream Winih theme for the launcher icon background.
cat > "$R/values/colors.xml" <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="ic_launcher_background">#FF0E4D2E</color>
</resources>
XML
echo "Seed Native branding applied (Winih logo, emerald theme)"
