# Swarasync

An aesthetic music app for Android with a liquid-glass interface.
**Made by Purva Panchal.**

## Highlights
- Liquid-glass look, with Glass Controls for Blur, Tint and Refraction
- Opening animation
- AI music assistant: chat or speak to play, queue, make mood playlists and set a sleep timer
- In-app updates
- Replay 2026, available from Home through November 2027
- Everything in BitChord v1.12

## Install
Open [Releases](https://github.com/purvapanchal95-boop/swarasync-/releases/latest),
download `Swarasync-v….apk` (the one without `_arm64` or similar in its name) and install it.
Later versions are offered inside the app.

| Device | File |
|---|---|
| Phone (Android 8 or newer) | `Swarasync-v….apk` |
| Older or low-end 32-bit phone | `Swarasync-v…_armeabi-v7a.apk` (smaller) |
| Android TV | `SwarasyncTV-v….apk` |
| Wear OS 3 or newer watch | `SwarasyncWear-v….apk` |

The watch app is a remote and companion for the phone app. Phones with about 4 GB of memory or less,
or older than Android 12, start with the heavier visual effects turned off.

## Free AI assistant
Go to **Settings > AI Assistant**, choose **Gemini (free tier)** and paste a key from
[aistudio.google.com](https://aistudio.google.com). The free tier has daily and per-minute limits.
The key stays on your phone. Never put it in this repo.

## How it stays up to date
Every day, `.github/workflows/build-apk.yml` checks for a new [BitChord release](https://github.com/TeamBitChord/BitChord/releases).
When there is one, it adds `swarasync-changes.patch`, applies the branding with `rebrand.py`,
builds signed APKs and publishes a release, which the app then offers as an update.

If BitChord has changed the same code as Swarasync, the build fails and an issue is opened in this repo.
The installed app keeps working until the patch is fixed.

GitHub can pause daily runs after 60 days without repository activity. Re-enable them from the **Actions** tab.

It needs two repository secrets: `KEYSTORE_BASE64` and `KEYSTORE_PASSWORD`.

## Built on BitChord
Swarasync is a fork of [BitChord](https://github.com/TeamBitChord/BitChord) by kushagrasinghx.
It is rebranded and restyled, and all original copyright notices are kept.

## License
Swarasync is free software under the GNU General Public License v3.0 (GPLv3),
the same license as BitChord. If you share this app, you must also share its source
under the same license.
