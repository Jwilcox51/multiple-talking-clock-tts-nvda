# Multiple Talking Clock TTS - NVDA global plugin prototype
# Copyright (C) 2026 Johnathon Wilcox
# Licensed under the GNU General Public License v2.0.
import os
import ctypes
import ui
from globalPluginHandler import GlobalPlugin
from scriptHandler import script

ADDON_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAMPLES = {
    "cirbic": ("Cirbic talking button clock", os.path.join(ADDON_DIR, "samples", "cirbic.mp3")),
    "reizen": ("Reizen talking atomic clock", os.path.join(ADDON_DIR, "samples", "reizen.mp3")),
    "verbaliseMale": ("Verbalise keychain clock male voice", os.path.join(ADDON_DIR, "samples", "verbalise-male.mp3")),
    "verbaliseFemale": ("Verbalise keychain clock female voice", os.path.join(ADDON_DIR, "samples", "verbalise-female.mp3")),
    "fiveSenses": ("Five Senses keychain clock", os.path.join(ADDON_DIR, "samples", "five-senses.mp3")),
    "utmostWatch": ("Utmost talking watch", os.path.join(ADDON_DIR, "samples", "utmost-watch.mp3")),
    "lifemaxWatch": ("LifeMax digital talking atomic watch", os.path.join(ADDON_DIR, "samples", "lifemax-watch.mp3")),
    "fiveSensesWatch": ("Five Senses talking atomic watch", os.path.join(ADDON_DIR, "samples", "five-senses-watch.mp3")),
    "timechantWatch": ("Timechant M109 talking watch", os.path.join(ADDON_DIR, "samples", "timechant-watch.mp3")),
    "atomicWatch": ("Talking atomic watch", os.path.join(ADDON_DIR, "samples", "atomic-watch.mp3")),
    "hearkentWatch": ("Hearkent atomic talking watch", os.path.join(ADDON_DIR, "samples", "hearkent-watch.mp3")),
}
_ALIAS = "multipleTalkingClockSample"

def _mci(command):
    return ctypes.windll.winmm.mciSendStringW(command, None, 0, None)

def _stop():
    _mci(f"close {_ALIAS}")

def _play_sample(key):
    label, path = SAMPLES[key]
    if not os.path.isfile(path):
        ui.message(f"{label} sample is not included yet.")
        return
    _stop()
    if _mci(f'open "{path}" type mpegvideo alias {_ALIAS}') != 0:
        ui.message(f"Could not play the {label} sample.")
        return
    if _mci(f"play {_ALIAS}") != 0:
        ui.message(f"Could not play the {label} sample.")
        _stop()
        return
    ui.message(f"Playing {label}.")

class GlobalPlugin(GlobalPlugin):
    scriptCategory = "Multiple Talking Clock TTS"

    @script(description="Play the Cirbic talking clock sample", gesture="kb:NVDA+alt+c")
    def script_playCirbic(self, gesture):
        _play_sample("cirbic")

    @script(description="Play the Reizen talking atomic clock sample", gesture="kb:NVDA+alt+r")
    def script_playReizen(self, gesture):
        _play_sample("reizen")

    @script(description="Play the Verbalise keychain clock male voice", gesture="kb:NVDA+alt+m")
    def script_playVerbaliseMale(self, gesture):
        _play_sample("verbaliseMale")

    @script(description="Play the Verbalise keychain clock female voice", gesture="kb:NVDA+alt+f")
    def script_playVerbaliseFemale(self, gesture):
        _play_sample("verbaliseFemale")

    @script(description="Play the Five Senses keychain clock sample", gesture="kb:NVDA+alt+5")
    def script_playFiveSenses(self, gesture):
        _play_sample("fiveSenses")

    @script(description="Play the Utmost talking watch sample", gesture="kb:NVDA+alt+u")
    def script_playUtmostWatch(self, gesture):
        _play_sample("utmostWatch")

    @script(description="Play the LifeMax digital talking atomic watch sample", gesture="kb:NVDA+alt+l")
    def script_playLifemaxWatch(self, gesture):
        _play_sample("lifemaxWatch")

    @script(description="Play the Five Senses talking watch sample", gesture="kb:NVDA+alt+6")
    def script_playFiveSensesWatch(self, gesture):
        _play_sample("fiveSensesWatch")

    @script(description="Play the Timechant M109 talking watch sample", gesture="kb:NVDA+alt+t")
    def script_playTimechantWatch(self, gesture):
        _play_sample("timechantWatch")

    @script(description="Play the talking atomic watch sample", gesture="kb:NVDA+alt+a")
    def script_playAtomicWatch(self, gesture):
        _play_sample("atomicWatch")

    @script(description="Play the Hearkent atomic talking watch sample", gesture="kb:NVDA+alt+h")
    def script_playHearkentWatch(self, gesture):
        _play_sample("hearkentWatch")

    @script(description="Stop the talking clock sample", gesture="kb:NVDA+alt+v")
    def script_stopSample(self, gesture):
        _stop()
        ui.message("Talking clock sample stopped.")

    def terminate(self):
        _stop()
        super().terminate()
