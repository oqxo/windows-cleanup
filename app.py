import os
import shutil
import tempfile
import ctypes
import subprocess


def get_disk_usage(path="C:\\"):
    total, used, free = shutil.disk_usage(path)
    return {
        "total_gb": total / (1024 ** 3),
        "used_gb": used / (1024 ** 3),
        "free_gb": free / (1024 ** 3)
    }


def print_usage(label, usage):
    print(f"\n[{label}]")
    print(f"Total: {usage['total_gb']:.2f} GB")
    print(f"Used : {usage['used_gb']:.2f} GB")
    print(f"Free : {usage['free_gb']:.2f} GB")


def remove_files(folder):
    if not os.path.exists(folder):
        return

    for root, dirs, files in os.walk(folder):
        for f in files:
            try:
                os.remove(os.path.join(root, f))
            except:
                pass

        for d in dirs:
            try:
                shutil.rmtree(os.path.join(root, d), ignore_errors=True)
            except:
                pass


def clean_user_temp():
    print("Cleaning User TEMP...")
    remove_files(tempfile.gettempdir())


def clean_windows_temp():
    print("Cleaning Windows TEMP...")
    remove_files(r"C:\Windows\Temp")


def clean_prefetch():
    print("Cleaning Prefetch...")
    remove_files(r"C:\Windows\Prefetch")


def clean_windows_update_cache():
    print("Cleaning Windows Update cache...")
    remove_files(r"C:\Windows\SoftwareDistribution\Download")


def empty_recycle_bin():
    print("Emptying Recycle Bin...")
    try:
        ctypes.windll.shell32.SHEmptyRecycleBinW(None, None, 1 | 2 | 4)
    except:
        pass


def run_disk_cleanup():
    print("Running Disk Cleanup...")
    try:
        subprocess.run("cleanmgr /verylowdisk", shell=True)
    except:
        pass


if __name__ == "__main__":

    print("\n========== BEFORE CLEANUP ==========")
    before = get_disk_usage("C:\\")
    print_usage("BEFORE", before)

    print("\n========== STARTING CLEANUP ==========")

    clean_user_temp()
    clean_windows_temp()
    clean_prefetch()
    clean_windows_update_cache()
    empty_recycle_bin()
    run_disk_cleanup()

    print("\n========== AFTER CLEANUP ==========")
    after = get_disk_usage("C:\\")

    print_usage("AFTER", after)

    recovered = after["free_gb"] - before["free_gb"]

    print("\n========== SUMMARY ==========")
    print(f"Space recovered: {recovered:.2f} GB")
    print("Cleanup completed successfully.")
