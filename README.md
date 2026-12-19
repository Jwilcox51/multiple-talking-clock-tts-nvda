# Multiple Talking Clock TTS

Prototype NVDA add-on collecting talking clock voices. Only each clock's own
voice is included, not the people reviewing them.

Commands: NVDA+Alt+C Cirbic talking button clock, NVDA+Alt+R Reizen talking
atomic clock, NVDA+Alt+M Verbalise male, NVDA+Alt+F Verbalise female,
NVDA+Alt+5 Five Senses keychain, NVDA+Alt+U Utmost talking watch,
NVDA+Alt+L LifeMax digital talking atomic watch, NVDA+Alt+6 Five Senses
talking atomic watch, NVDA+Alt+T Timechant M109 talking watch (sample
pending extraction), NVDA+Alt+A talking atomic watch, NVDA+Alt+H Hearkent
atomic talking watch, NVDA+Alt+V stop. Each clock or watch voice is kept
separate with its own command. The Hearkent sample was extracted voice-only
from a recording Johnathon made of his own watch on 2026-12-19; voice and
recording rights for redistribution are not yet confirmed.

This plays recorded samples; it is not a full text-to-speech synthesizer yet.

## Credits

Built with Muse from Meta (Angie), working with Johnathon Wilcox.
GitHub collaboration has been requested; GitHub Copilot had not been used
to build this add-on as of version 0.9.0.

## AI disclosure for NV Access review

Built with Muse from Meta (Angie), working with Johnathon Wilcox. GitHub collaboration has been requested; GitHub Copilot had not been used as of this version. This disclosure is included so NV Access can verify how the add-on was created before release.

Target Python: 3.13, 64-bit (NVDA 2026.1+).

Compatible with the current Python version used by NVDA 2026 and later: Python 3.13, 64-bit.

Architecture: pure Python, no native DLLs, so the code is compatible with both 64-bit NVDA 2026+ (Python 3.13) and older 32-bit NVDA versions that cannot support 64-bit, subject to NVDA API compatibility and testing.
