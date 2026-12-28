"""Was sieht ein Programm von dem Rechner, auf dem es läuft?"""
import platform


def lesen(datei):
    try:
        return open(datei).read().strip()
    except OSError as fehler:
        return f"nicht lesbar ({fehler.strerror})"


print("Kernel:       ", platform.release())
print("Startbefehl:  ", lesen("/proc/cmdline")[:80])
print("Kernel-Module:", len([z for z in lesen("/proc/modules").splitlines() if " " in z and "lesbar" not in z]))
