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

---

## ⚙️ ENGINEERING & DEVELOPMENT NOTES

HAY Kernel KSU dikembangkan melalui pendekatan rekayasa kernel yang berfokus pada sinkronisasi konfigurasi, integrasi hardware, dan optimalisasi sistem. Setiap racikan diarahkan untuk memanfaatkan kemampuan Qualcomm SM6115 (Bengal) secara lebih terukur tanpa mengabaikan stabilitas perangkat.

### ⚡ CPU FREQUENCY ENGINEERING

Penyesuaian frekuensi CPU Gold dan Silver menggunakan perhitungan berbasis kristal 19.2 MHz dan pemetaan L-val. Target frekuensi dikaitkan dengan konfigurasi `bengal.dtsi` serta OSM LUT pada `qcom-cpufreq-hw.c`.

### 🎮 GPU PERFORMANCE

Pengembangan Adreno 610 mencakup penyesuaian target frekuensi hingga 1200 MHz melalui `bengal-gpu.dtsi`, dengan perhatian terhadap konfigurasi KGSL, pengelolaan daya, dan temperatur.

### 🛡️ KERNELSU INTEGRATION

Integrasi KernelSU menggunakan pendekatan manual melalui beberapa komponen filesystem dan input kernel, termasuk `fs/exec.c`, `fs/open.c`, `fs/read_write.c`, serta `drivers/input/input.c`.

### 🖥️ DISPLAY & HARDWARE CONFIGURATION

Penyesuaian refresh rate display menjadi bagian dari eksplorasi konfigurasi perangkat, dengan mempertimbangkan kemampuan panel serta dukungan driver.

### 🔬 SOURCE & BUILD ENGINEERING

Pengembangan dilakukan melalui pemeriksaan source, konfigurasi defconfig, Device Tree, driver, toolchain, dan build script.

Seluruh proses pengelolaan source dan persiapan kompilasi tetap menggunakan **Termux sebagai lingkungan kerja utama**, dengan GitHub sebagai pendukung pengelolaan repository dan otomatisasi build.

---

## 🧬 DEVELOPMENT PHILOSOPHY

> **NO ACC NO RUN.**
>
> **NO CEK NO QUICK FIX.**

Setiap perubahan harus memiliki dasar teknis yang jelas. Tidak ada optimasi yang hanya mengandalkan asumsi, tidak ada klaim fitur tanpa pemeriksaan, dan tidak ada modifikasi tanpa memahami hubungan antar-komponen kernel.

**SOURCE → ANALYSIS → IMPLEMENTATION → BUILD → VALIDATION**

Kompilasi berhasil bukan berarti seluruh fitur telah berfungsi. Pengujian pada perangkat tetap menjadi bagian penting sebelum sebuah pengembangan dinyatakan berhasil.

---

## 🚧 PENGEMBANGAN MASIH BERLANJUT

HAY Kernel KSU bukan proyek yang berhenti pada satu hasil kompilasi. Pengembangan akan terus berjalan melalui riset, eksperimen, penyempurnaan konfigurasi, serta integrasi berbagai komponen hardware dan software.

### NEXT DEVELOPMENT DIRECTION

- CPU performance & adaptive frequency management.
- GPU optimization & graphics efficiency.
- Memory management & resource utilization.
- Thermal regulation & power efficiency.
- KernelSU integration & compatibility.
- System stability & hardware validation.

Setiap pengembangan dilakukan secara bertahap dengan mempertimbangkan kemampuan hardware, kompatibilitas source, dan hasil pengujian aktual.

*More research. More refinement. More possibilities.*

---

<p align="center">

# SHE HAY KERNEL

**BUILT WITH PURPOSE. ENGINEERED WITH PRECISION.**

*The development never stops.*

</p>

---
