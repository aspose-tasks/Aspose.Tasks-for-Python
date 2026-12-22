"""System font names and folders for the rendering examples.

Only the Python standard library and operating-system facilities are used.
The default is a conventional text font, not necessarily the desktop UI font.
"""
import ctypes
import os
from pathlib import Path
import platform
import subprocess


def get_font_folders():
    override = os.environ.get("ASPOSE_TASKS_FONT_DIR")
    if override:
        return [override]

    system = platform.system()
    if system == "Windows":
        folders = [
            Path(os.environ.get("SystemRoot", r"C:\Windows")) / "Fonts"
        ]
    elif system == "Darwin":
        folders = [
            Path("/System/Library/Fonts"),
            Path("/Library/Fonts"),
            Path.home() / "Library/Fonts",
        ]
    else:
        folders = [
            Path("/usr/share/fonts"),
            Path("/usr/local/share/fonts"),
            Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local/share") / "fonts",
            Path.home() / ".fonts",
        ]

    return [str(folder) for folder in folders if folder.is_dir()]



def _linux_fonts():
    default = subprocess.check_output(
        ["fc-match", "-f", "%{family[0]}", "sans-serif"], encoding="utf-8"
    ).strip()
    families = subprocess.check_output(
        ["fc-list", "-f", "%{family}\n"], encoding="utf-8"
    )
    # Fontconfig can report several family names for one font (e.g. condensed).
    return default, {
        name.strip() for line in families.splitlines()
        for name in line.split(",") if name.strip()
    }


def _windows_fonts():
    from ctypes import wintypes

    class LOGFONTW(ctypes.Structure):
        _fields_ = [
            ("lfHeight", wintypes.LONG), ("lfWidth", wintypes.LONG),
            ("lfEscapement", wintypes.LONG), ("lfOrientation", wintypes.LONG),
            ("lfWeight", wintypes.LONG), ("lfItalic", wintypes.BYTE),
            ("lfUnderline", wintypes.BYTE), ("lfStrikeOut", wintypes.BYTE),
            ("lfCharSet", wintypes.BYTE), ("lfOutPrecision", wintypes.BYTE),
            ("lfClipPrecision", wintypes.BYTE), ("lfQuality", wintypes.BYTE),
            ("lfPitchAndFamily", wintypes.BYTE),
            ("lfFaceName", wintypes.WCHAR * 32),
        ]

    user32 = ctypes.windll.user32
    gdi32 = ctypes.windll.gdi32
    callback_type = ctypes.WINFUNCTYPE(
        ctypes.c_int, ctypes.POINTER(LOGFONTW), ctypes.c_void_p,
        wintypes.DWORD, wintypes.LPARAM
    )
    user32.GetDC.argtypes = [wintypes.HWND]
    user32.GetDC.restype = wintypes.HDC
    user32.ReleaseDC.argtypes = [wintypes.HWND, wintypes.HDC]
    user32.ReleaseDC.restype = ctypes.c_int
    gdi32.EnumFontFamiliesExW.argtypes = [
        wintypes.HDC, ctypes.POINTER(LOGFONTW), callback_type,
        wintypes.LPARAM, wintypes.DWORD
    ]
    gdi32.EnumFontFamiliesExW.restype = ctypes.c_int
    families = set()

    @callback_type
    def collect(font, metrics, font_type, data):
        name = font.contents.lfFaceName
        # TRUETYPE_FONTTYPE; omit vertical writing aliases.
        if font_type & 4 and name and not name.startswith("@"):
            families.add(name)
        return 1

    dc = user32.GetDC(None)
    if not dc:
        raise OSError("Could not obtain a Windows device context for font enumeration.")
    try:
        query = LOGFONTW()
        query.lfCharSet = 1  # DEFAULT_CHARSET: enumerate all families.
        gdi32.EnumFontFamiliesExW(dc, ctypes.byref(query), collect, 0, 0)
    finally:
        user32.ReleaseDC(None, dc)
    return "Segoe UI", families


def _macos_fonts():
    ct = ctypes.CDLL("/System/Library/Frameworks/CoreText.framework/CoreText")
    cf = ctypes.CDLL("/System/Library/Frameworks/CoreFoundation.framework/CoreFoundation")
    pointer = ctypes.c_void_p
    index = ctypes.c_long
    ct.CTFontManagerCopyAvailableFontFamilyNames.argtypes = []
    ct.CTFontManagerCopyAvailableFontFamilyNames.restype = pointer
    cf.CFArrayGetCount.argtypes = [pointer]
    cf.CFArrayGetCount.restype = index
    cf.CFArrayGetValueAtIndex.argtypes = [pointer, index]
    cf.CFArrayGetValueAtIndex.restype = pointer
    cf.CFStringGetLength.argtypes = [pointer]
    cf.CFStringGetLength.restype = index
    cf.CFStringGetCString.argtypes = [
        pointer, ctypes.c_char_p, index, ctypes.c_uint32
    ]
    cf.CFStringGetCString.restype = ctypes.c_ubyte
    cf.CFRelease.argtypes = [pointer]
    cf.CFRelease.restype = None

    array = ct.CTFontManagerCopyAvailableFontFamilyNames()
    if not array:
        raise RuntimeError("CoreText did not return available font families.")
    families = set()
    try:
        for i in range(cf.CFArrayGetCount(array)):
            value = cf.CFArrayGetValueAtIndex(array, i)
            buffer = ctypes.create_string_buffer(4 * cf.CFStringGetLength(value) + 1)
            if cf.CFStringGetCString(value, buffer, len(buffer), 0x08000100):
                name = buffer.value.decode("utf-8")
                # Hidden system UI fonts are not suitable for explicit rendering.
                if name and not name.startswith("."):
                    families.add(name)
    finally:
        cf.CFRelease(array)
    return "Helvetica", families


def _select_fonts():
    system = platform.system()
    if system == "Windows":
        default, families = _windows_fonts()
        preferred = ("Arial", "Times New Roman")
    elif system == "Darwin":
        default, families = _macos_fonts()
        preferred = ("Times New Roman", "Helvetica Neue", "Menlo")
    else:
        default, families = _linux_fonts()
        preferred = ("DejaVu Serif", "Liberation Serif", "Noto Serif",
                     "DejaVu Sans Condensed", "DejaVu Sans Mono")

    names = {name.casefold(): name for name in sorted(families)}
    default = names.get(default.casefold())
    if not default:
        default = next((names[name.casefold()] for name in
                        ("Arial", "Helvetica", "DejaVu Sans", "Liberation Sans", "Noto Sans")
                        if name.casefold() in names), None)
    if not default and names:
        default = next(iter(names.values()))
    if default is None:
        raise RuntimeError("No system font families found. Install TrueType fonts.")
    alternatives = {key: name for key, name in names.items()
                    if key != default.casefold()}
    if not alternatives:
        raise RuntimeError("The font examples require two distinct system font names.")
    custom = next((alternatives[name.casefold()] for name in preferred
                   if name.casefold() in alternatives), None)
    return default, custom or next(iter(alternatives.values()))


DEFAULT_SYSTEM_FONT, CUSTOM_SYSTEM_FONT = _select_fonts()
