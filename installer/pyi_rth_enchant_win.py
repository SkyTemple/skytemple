import ctypes
import os
import sys

# Preload pyenchant's MinGW libintl-8.dll before gvsbuild's _internal\libintl-8.dll
# is loaded by gi, avoiding WinError 127 when pyenchant later loads libenchant-2.dll.
if sys.platform == "win32" and getattr(sys, "frozen", False):
    enchant_intl = os.path.join(sys._MEIPASS, "enchant", "data", "mingw64", "bin", "libintl-8.dll")
    if os.path.isfile(enchant_intl):
        ctypes.CDLL(enchant_intl)
