package dev.nxnative.android;

import android.content.Context;

import java.util.Arrays;
import java.util.Collections;
import java.util.HashSet;
import java.util.Map;
import java.util.Set;

/**
 * PEANUTS-JOY (private build, intentionally deviating from upstream conventions): the locked settings for every game on the Motorola G67 Power
 * 5G (Snapdragon 7s Gen 2, Adreno 710, 8 GB RAM). The aim is the most stable settings for 30 fps in Lumiose City; where quality and frame-rate stability
 * trade off, stability wins. The resolution scale is NOT locked (the player keeps changing it); the GPU driver is NOT locked either (Turnip is only the
 * default, from the game.tsv recommend row: the player's own driver pick still wins).
 *
 * The locks live in the getters (Prefs, ScreenMode, GameUpscaler, Lsfg), never in the stored values, so "Reset to defaults" stays safe: it only removes
 * stored values, and the getters still return the locked ones for this phone. They apply to every game (and to the global Settings screen, where the
 * title is null) when the phone's own driver reports this GPU (gpu.device 0x7010000, the raw VkPhysicalDeviceProperties.deviceID:
 * dm/gfx/vk_android/vka_readiness.c), so other phones are untouched. Before the first readiness check has run on the phone's own driver there are no
 * facts yet, so the locks wait for them; the check runs before every game start, and the locks are in force from the first real start on.
 * The one exception is the resolution scale's 0.5x starting value, which stays Z-A-only (seedResScale): lighter games start at their own default.
 */
final class JoyLock {
    private JoyLock() {}

    /** Pokemon Legends: Z-A */
    static final String TITLE_ID = "0100F43008C44000";
    /** Adreno 710 (Motorola G67 Power 5G): Vulkan properties screenshot, 2026-12-01 */
    static final int GPU_DEVICE = 0x7010000;
    static final int GPU_VENDOR = 0x5143;

    /** Whether the locked settings apply here: every game on this GPU. A null titleId is the global Settings screen: the locks hold there too. facts() is empty until a readiness check has run on the phone's own driver. */
    static boolean locked(Context c, String titleId) {
        Map<String, String> sys = Prefs.facts(c, Recommend.SYSTEM);
        if (sys == null || !sys.containsKey("gpu.device") || !sys.containsKey("gpu.vendor")) return false;
        try {
            return Long.decode(sys.get("gpu.device")) == GPU_DEVICE && Long.decode(sys.get("gpu.vendor")) == GPU_VENDOR;
        } catch (NumberFormatException e) {
            return false;
        }
    }

    /** The Z-A-only gate the res-scale seed keeps: this game on this GPU. */
    private static boolean isZa(Context c, String titleId) {
        return titleId != null && TITLE_ID.equals(titleId) && locked(c, titleId);
    }

    /** The line the locked rows show, in Game settings and the in-game panel */
    static String note() { return "Locked in this build"; }

    /**
     * The environment keys a user line must not override for any game (env.txt, the game's own lines, env-&lt;title ID&gt;.txt, Advanced switches):
     * the launcher's locked lines win. The resolution scale (DM_RES_SCALE) is deliberately not among them: the player keeps changing it. The GPU driver
     * (DM_VK_DRIVER) is not among them either: the driver stays changeable.
     */
    static Set<String> lockedEnvKeys() {
        return Collections.unmodifiableSet(new HashSet<>(Arrays.asList(
                "DM_OPMODE",              // Console mode: Handheld
                "DM_FPS_LIMIT", "DM_FPS_TARGET", "DM_FPSLOCKER", "DM_FPSLOCKER_PLAN", "DM_FPSLOCKER_INTERVAL", "DM_FPSLOCKER_OWNED",
                "DM_PRESENT_INTERVAL",    // the cap's pacing
                "DM_LSFG", "DM_LSFG_MULT", "DM_LSFG_TARGET", "DM_LSFG_FLOW", "DM_LSFG_DLL", "DM_LSFG_MIN_FPS",   // frame generation: off
                "DM_VK_NDSR", "DM_VK_NDSR_SHARP", "DM_VK_FSR", "DM_VK_FSR_SHARP", "DM_VK_PRESENT_NEAREST",   // upscaler: SGSR 1
                "DM_VK_PSO_ASYNC",        // background pipelines: on
                "DM_MEM_FILEBACK", "DM_MEM_FILEBACK_KINDS",   // RAM saver: on
                "DM_VK_INSTANCE", "DM_VK_CLASSIC_RP",         // instanced draws / classic render passes: off
                "DM_VK_GPU_FLOOR", "DM_VK_GPU_FLOOR_ADPF")));   // GPU clock floor: the host default (100)
    }

    /**
     * The resolution scale's starting value for Z-A only, 0.5x, written once: only when the game has no value of its own, and only once per
     * install (the marker survives "Reset to defaults", so a reset goes back to the global default instead of re-seeding). The player can change it
     * afterwards; the seed never runs again. Other games keep their own default: they are lighter than Z-A and need no 0.5x start.
     */
    static void seedResScale(Context c, String titleId) {
        if (!isZa(c, titleId)) return;
        String key = Prefs.gameKey(ResScale.KEY, titleId), marker = Prefs.gameKey("res_scale_seeded", titleId);
        if (Prefs.of(c).contains(key) || Prefs.of(c).getBoolean(marker, false)) return;
        Prefs.of(c).edit().putInt(key, 2).putBoolean(marker, true).commit();   // ResScale quarters: 2 = 0.5x
    }
}
