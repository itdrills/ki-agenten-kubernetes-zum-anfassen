"""Misst zwei Arten von Arbeit: reines Rechnen und viele kleine Anfragen an den Kernel."""
import os
import time

start = time.perf_counter()
sum(i * i for i in range(5_000_000))
print(f"Rechnen:  {time.perf_counter() - start:.2f} s")

start = time.perf_counter()
for _ in range(100_000):
    os.stat("/etc/hostname")
print(f"Anfragen: {time.perf_counter() - start:.2f} s")
