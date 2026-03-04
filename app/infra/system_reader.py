import os
import psutil
import time


LOG_FILE_PATH = r"D:\gpu_log.csv"


def read_afterburner_temps():
    if not os.path.exists(LOG_FILE_PATH):
        return None, None

    with open(LOG_FILE_PATH, "r", encoding="latin-1") as file:
        lines = file.readlines()

    # Percorre de baixo para cima procurando última linha de dados (80,)
    for line in reversed(lines):
        if line.startswith("80,"):
            parts = [p.strip() for p in line.split(",")]

            try:
                gpu_temp = float(parts[2])
                cpu_temp = float(parts[4])
                return cpu_temp, gpu_temp
            except (ValueError, IndexError):
                continue

    return None, None

_last_disk = psutil.disk_io_counters()
_last_time = time.time()

def read_ssd_usage():
    global _last_disk, _last_time

    current_disk = psutil.disk_io_counters()
    current_time = time.time()

    bytes_diff = (
        (current_disk.read_bytes + current_disk.write_bytes) -
        (_last_disk.read_bytes + _last_disk.write_bytes)
    )

    time_diff = current_time - _last_time

    _last_disk = current_disk
    _last_time = current_time

    if time_diff <= 0:
        return 0

    bytes_per_sec = bytes_diff / time_diff
    mb_per_sec = bytes_per_sec / (1024 * 1024)

    return round(mb_per_sec, 2)