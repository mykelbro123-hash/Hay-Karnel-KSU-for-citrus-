# HAY Kernel KSU — POCO M3 (`citrus`) / Redmi 9T (`lime`)

Kernel Linux **4.19.157** (`bengal` / SM6115) yang dibangun dengan standar validasi ketat setelah puluhan kali eksperimen & riset.

## Spesifikasi & Fitur Utama
- **Base Kernel:** Linux `4.19.157` (`vendor/chime_defconfig`, OSS & Hybrid Vendor compatible: Android 11–15)
- **Root Solution:** KernelSU (Manual Hook terintegrasi pada `fs/exec.c`, `fs/open.c`, `fs/read_write.c`, dan `drivers/input/input.c`)
- **CPU Overclock:** Hingga **2515.2 MHz** (`lval = 131` berbasis kristal `19.2 MHz`) & **2323.2 MHz** (`lval = 121`) yang disinkronkan langsung antara `bengal.dtsi` dan register hardware OSM LUT (`drivers/cpufreq/qcom-cpufreq-hw.c`)
- **GPU Overclock:** Adreno 610 hingga **1200 MHz** (`bengal-gpu.dtsi`)
- **Display OC:** Refresh rate layar yang telah disesuaikan

## Catatan Teknis Penting (Pelajaran Riset)
1. **Aturan Kristal 19.2 MHz (`L-val`):** Frekuensi CPU pada Snapdragon 662 (`bengal`) wajib kelipatan bulat dari `19.2 MHz` (`131 × 19200 kHz = 2515200 kHz`), serta diprogram ke register hardware `base_freq` & `base_volt` melalui `writel_relaxed`.
2. **SOP Pengembangan:**
   - *No Audit, No Patch*
   - *No Acc, No Run*
   - *No Cek, No Build*
   - *No Proof, No Claim*
   - *No Device Test, No Stability Claim*
