from pathlib import Path

root = Path(".")
dts = root / "arch/arm64/boot/dts/vendor/qcom/bengal.dtsi"
config = root / "arch/arm64/configs/vendor/citrus-stock-perf_defconfig"

print("\n========== SHE HAY VALIDATOR ==========")

if dts.exists():
    s = dts.read_text()
    print("[CPU] DTSI             : FOUND")
    for name in ("table-0", "table-1"):
        import re
        m = re.search(r"qcom,cpufreq-" + name + r"\s*=\s*(.*?);", s, re.S)
        print(f"[CPU] {name:18}:", "FOUND" if m else "FAIL")
else:
    print("[CPU] DTSI             : FAIL")

if config.exists():
    c = config.read_text()
    for option in ("CONFIG_KSU=y",
                   "CONFIG_CPU_FREQ_DEFAULT_GOV_SCHEDUTIL=y",
                   "CONFIG_SCHED_WALT=y",
                   "CONFIG_SCHED_TUNE=y"):
        print(f"[CONFIG] {option:42}:", "PASS" if option in c else "CHECK")
else:
    print("[CONFIG] DEFCONFIG      : FAIL")

print("[GPU] OPP              : CHECK")
print("[DISPLAY] 75Hz          : CHECK")
print("[REGULATOR]             : CHECK")
print("[THERMAL]               : CHECK")
print("[FIRMWARE]              : CHECK")
print("---------------------------------------")
print("FINAL: BUILD AND HARDWARE VALIDATION REQUIRED")
