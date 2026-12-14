#!/usr/bin/env python3
"""SeedSX2 patch: ARMSX2 3.0.3 (GPL-3.0, github.com/ARMSX2/ARMSX2) -> SeedSX2.
Pink UI yang beneran kelihatan, nama SeedSX2, logo biji pink, dan satu
pengaturan gabungan lancar+adem buat Motorola G67 Power 5G.
Setiap sub() assert: kalau upstream berubah, build gagal keras, bukan diam-diam salah.
"""
import pathlib

def sub(path, old, new):
    p = pathlib.Path(path); t = p.read_text()
    assert old in t, (path, old[:80])
    p.write_text(t.replace(old, new, 1))

A = 'platforms/android/app/src/main'
THEME = f'{A}/java/com/armsx2/ui/theme/Theme.kt'
COLOR = f'{A}/java/com/armsx2/ui/theme/Color.kt'
COLORS = f'{A}/java/com/armsx2/ui/Colors.kt'
XMB = f'{A}/java/com/armsx2/ui/home/XmbGlView.kt'
SETTINGS = f'{A}/java/com/armsx2/config/Settings.kt'
GRADLE = 'platforms/android/app/build.gradle.kts'

# --- Nama ---
sub(f'{A}/res/values/strings.xml',
    '<string name="app_name">ARMSX2</string>',
    '<string name="app_name">SeedSX2</string>')
sub(f'{A}/res/values/strings.xml',
    '<string name="app_name_nightly">ARMSX2 Nightly</string>',
    '<string name="app_name_nightly">SeedSX2</string>')

# --- UI pink beneran kelihatan ---
# Tema Pink bawaan ARMSX2 permukaannya nyaris hitam (pelajaran seed3ds:
# pink tidak kelihatan). Perkuat permukaan pink di semua skema.
for old, new in [
    ('val ArmsBlue = Color(0xFF4C8DFF)', 'val ArmsBlue = Color(0xFFE21556)'),
    ('val ArmsBlueBright = Color(0xFF73A8FF)', 'val ArmsBlueBright = Color(0xFFFF7FB8)'),
    ('val ArmsCyan = Color(0xFF48D7F0)', 'val ArmsCyan = Color(0xFFFFA6D2)'),
    ('val ArmsViolet = Color(0xFF8B7CFF)', 'val ArmsViolet = Color(0xFFC94F8C)'),
    ('val NightBackground = Color(0xFF0A1C36)', 'val NightBackground = Color(0xFF33101F)'),
    ('val NightSurface = Color(0xFF13284A)', 'val NightSurface = Color(0xFF42182A)'),
    ('val NightSurfaceRaised = Color(0xFF1A3357)', 'val NightSurfaceRaised = Color(0xFF552238)'),
    ('val NightOutline = Color(0xFF2F4E76)', 'val NightOutline = Color(0xFF8A4A66)'),
    ('val NightTextMuted = Color(0xFF9BAAC0)', 'val NightTextMuted = Color(0xFFE8B9CC)'),
    ('val DayBackground = Color(0xFFF4F7FC)', 'val DayBackground = Color(0xFFFFE4EE)'),
    ('val DaySurface = Color(0xFFFFFFFF)', 'val DaySurface = Color(0xFFFFF0F6)'),
    ('val DaySurfaceRaised = Color(0xFFEAF0F9)', 'val DaySurfaceRaised = Color(0xFFFFD7E7)'),
    ('val DayOutline = Color(0xFFC7D3E4)', 'val DayOutline = Color(0xFFF2A9C6)'),
    ('val DayText = Color(0xFF111722)', 'val DayText = Color(0xFF3A1224)'),
    ('val DayTextMuted = Color(0xFF53647B)', 'val DayTextMuted = Color(0xFF8A4A66)'),
]:
    sub(COLOR, old, new)

# Default tema = Pink (bukan System), fallback juga Pink.
sub(THEME, 'val mode = mutableStateOf(ThemeMode.System)',
    'val mode = mutableStateOf(ThemeMode.Pink) // SeedSX2: pink dari awal')
sub(THEME, 'val stored = MainActivityRuntime.prefs.getString(PreferenceKey, ThemeMode.System.name)',
    'val stored = MainActivityRuntime.prefs.getString(PreferenceKey, ThemeMode.Pink.name)')
sub(THEME, 'mode.value = ThemeMode.entries.firstOrNull { it.name == stored } ?: ThemeMode.Blue',
    'mode.value = ThemeMode.entries.firstOrNull { it.name == stored } ?: ThemeMode.Pink')
# Permukaan skema Pink diperkuat biar pink-nya kelihatan, bukan nyaris hitam.
sub(THEME,
    'accent = Color(0xFFFFA6D2), accentContainer = Color(0xFF63284A), onAccentContainer = Color(0xFFFFD9E9),\n    background = Color(0xFF1A0F16), surface = Color(0xFF22141D), surfaceRaised = Color(0xFF301C29),\n    outline = Color(0xFF4E3241),',
    'accent = Color(0xFFFF7FB8), accentContainer = Color(0xFF7A2E52), onAccentContainer = Color(0xFFFFD9E9),\n    background = Color(0xFF33101F), surface = Color(0xFF42182A), surfaceRaised = Color(0xFF552238),\n    outline = Color(0xFF8A4A66),')
# Latar gelombang library: pink, bukan biru bawaan.
sub(THEME, 'const val DefaultDisplayColor: Int = 0xFF2E75F5.toInt()',
    'const val DefaultDisplayColor: Int = 0xFFE84393.toInt() // SeedSX2 pink')
sub(THEME, 'val stored = MainActivityRuntime.prefs.getInt(Key, 0)',
    'val stored = MainActivityRuntime.prefs.getInt(Key, 0xFFE84393.toInt()) // SeedSX2: pink bila belum dipilih')
sub(XMB, 'private val BG_TOP = floatArrayOf(0.02f, 0.07f, 0.20f)',
    'private val BG_TOP = floatArrayOf(0.20f, 0.02f, 0.10f) // SeedSX2 pink gelap')
sub(XMB, 'private val BG_BOT = floatArrayOf(0.18f, 0.46f, 0.96f)',
    'private val BG_BOT = floatArrayOf(0.91f, 0.26f, 0.58f) // SeedSX2 pink')
sub(COLORS, 'val pasx2_blue = Color(0xFF4C8DFF)',
    'val pasx2_blue = Color(0xFFFF7FB8) // SeedSX2 pink')

for old, new in [
    ('<color name="purple_200">#FFBB86FC</color>', '<color name="purple_200">#FFFFA6D2</color>'),
    ('<color name="purple_500">#FF6200EE</color>', '<color name="purple_500">#FFE21556</color>'),
    ('<color name="purple_700">#FF3700B3</color>', '<color name="purple_700">#FFB30F45</color>'),
    ('<color name="teal_200">#FF03DAC5</color>', '<color name="teal_200">#FFFFC7DA</color>'),
    ('<color name="teal_700">#FF018786</color>', '<color name="teal_700">#FFD6336C</color>'),
]:
    sub(f'{A}/res/values/colors.xml', old, new)
sub(f'{A}/res/values/themes.xml', '<item name="android:windowBackground">#FFF4F7FC</item>',
    '<item name="android:windowBackground">#FFFFE4EE</item>')
sub(f'{A}/res/values/themes.xml', '<item name="android:windowBackground">#FF080B11</item>',
    '<item name="android:windowBackground">#FF33101F</item>')
for old, new in [('#061021', '#FFD7E7'), ('#0B1D38', '#FFA6D2'), ('#102B50', '#FF7FB8')]:
    sub(f'{A}/res/drawable/ic_launcher_background.xml', old, new)

# --- Satu pengaturan gabungan lancar+adem (bawaan install baru) ---
# Sudah bawaan upstream dan TIDAK diubah: renderer Vulkan, resolusi 1x
# (bawaan PS2), cache shader nyala, FXAA/CAS/upscaler/anisotropy mati,
# skip duplicate frames nyala, frame limiter nyala 100%.
sub(SETTINGS, 'val fpsLimit: Int = 0,',
    'val fpsLimit: Int = 30, // SeedSX2: batas tampil 30 fps, kecepatan game tetap penuh, HP adem')
sub(SETTINGS, 'val coalesceRenderPasses: Boolean = false,',
    'val coalesceRenderPasses: Boolean = true, // SeedSX2: GPU tiling Adreno, hasil sama, kerja lebih ringan')
sub(SETTINGS, 'val autoTune: Boolean = false,',
    'val autoTune: Boolean = true, // SeedSX2: game berat dibantu cari pengaturan lancar sendiri')

# --- Updater bawaan dimatikan: SeedSX2 jangan update jadi ARMSX2 resmi ---
sub(GRADLE, 'buildConfigField("boolean", "IN_APP_UPDATER", "true")',
    'buildConfigField("boolean", "IN_APP_UPDATER", "false") // SeedSX2')

# --- Logo biji pink di semua tempat ikon ---
from PIL import Image
logo = Image.open('seedsx2-assets/seedsx2-logo.png').convert('RGB')
res = pathlib.Path(f'{A}/res')
logo.resize((1024, 1024)).save(res / 'drawable' / 'savetowerforeground.png')
logo.resize((512, 512)).save(res / 'drawable-nodpi' / 'ic_launcher_monochrome_art.png')
print('patched OK: nama, pink, lancar+adem, updater mati, logo')
