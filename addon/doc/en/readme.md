# Multiple Talking Clock TTS

Version 0.9.0, by Johnathon Wilcox.

A prototype NVDA add-on collecting talking clock voices. Only the clock's own voice is included, not reviewers.

## Commands

- **NVDA+Alt+C** — play the Cirbic talking button clock sample
- **NVDA+Alt+R** — play the Reizen talking atomic clock sample
- **NVDA+Alt+M** — play the Verbalise keychain clock male voice
- **NVDA+Alt+F** — play the Verbalise keychain clock female voice
- **NVDA+Alt+5** — play the Five Senses keychain clock sample
- **NVDA+Alt+U** — play the Utmost talking watch sample
- **NVDA+Alt+L** — play the LifeMax digital talking atomic watch sample
- **NVDA+Alt+6** — Five Senses talking atomic watch
- **NVDA+Alt+T** — Timechant M109 talking watch (sample pending extraction)
- **NVDA+Alt+A** — Talking atomic watch
- **NVDA+Alt+H** — Hearkent atomic talking watch
- **NVDA+Alt+V** — stop

This plays recorded samples; it is not a full text-to-speech synthesizer yet.

## Credits

Built with Muse from Meta (Angie), working with Johnathon Wilcox.
GitHub collaboration has been requested; GitHub Copilot had not been used
to build this add-on as of version 0.9.0.

## AI disclosure for NV Access review

Built with Muse from Meta (Angie), working with Johnathon Wilcox. GitHub collaboration has been requested; GitHub Copilot had not been used as of this version. This disclosure is included so NV Access can verify how the add-on was created before release.

Compatible with the current Python version used by NVDA 2026 and later: Python 3.13, 64-bit.

Architecture: pure Python, no native DLLs, so the code is compatible with both 64-bit NVDA 2026+ (Python 3.13) and older 32-bit NVDA versions that cannot support 64-bit, subject to NVDA API compatibility and testing.
