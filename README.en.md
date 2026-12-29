![Xuan · FPGA and Embedded Systems](banner.svg)

**[中文](https://github.com/kgkjkjkk/kgkjkjkk/blob/main/README.md) · [Interactive portfolio](https://kgkjkjkk.github.io/) · [Print résumé (Chinese)](https://kgkjkjkk.github.io/resume.html)**

Electronics and Information Engineering, class of 2027. I am looking for embedded development, hardware design or FPGA verification internships and graduate roles, preferably in Shenzhen.

### [Explore the STM32F401 expansion board](https://kgkjkjkk.github.io/#board)

I routed a four-layer, 72 × 75 mm board for the NUCLEO-F401RE. Select I²C, I²S or ADC to highlight the actual traces. J3 and J4 share the same bus but reverse the supply and ground pins. KiCad reported no ERC or DRC violations under the configured rules. Mechanical fit and power checks are pending before fabrication.

| Project | Evidence | CI |
| --- | --- | --- |
| [RV32I cores](https://github.com/kgkjkjkk/rv32i-pipeline) | 38 instruction kinds, ECALL and EBREAK | [![RV32I cores CI](https://github.com/kgkjkjkk/rv32i-pipeline/actions/workflows/rtl.yml/badge.svg)](https://github.com/kgkjkjkk/rv32i-pipeline/actions/runs/52024448824) |
| [STM32 monitor](https://github.com/kgkjkjkk/stm32f401-env-monitor) | FreeRTOS port, Modbus RTU and simulated bus | [![STM32 monitor CI](https://github.com/kgkjkjkk/stm32f401-env-monitor/actions/workflows/test.yml/badge.svg)](https://github.com/kgkjkjkk/stm32f401-env-monitor/actions/runs/52024380349) |
| [SmartMist board](https://github.com/kgkjkjkk/smartmist-control) | V7.0 design notes and control tests | [![SmartMist board CI](https://github.com/kgkjkjkk/smartmist-control/actions/workflows/test.yml/badge.svg)](https://github.com/kgkjkjkk/smartmist-control/actions/runs/51969850371) |
| [UART FIFO](https://github.com/kgkjkjkk/fpga-uart-fifo) | 8N1 loopback, overflow and invalid stop bits | [![UART FIFO CI](https://github.com/kgkjkjkk/fpga-uart-fifo/actions/workflows/test.yml/badge.svg)](https://github.com/kgkjkjkk/fpga-uart-fifo/actions/runs/51969717265) |
| [Dual mic lab](https://github.com/kgkjkjkk/dual-mic-lab) | Synthetic stereo fixtures and level analysis | [![Dual mic lab CI](https://github.com/kgkjkjkk/dual-mic-lab/actions/workflows/test.yml/badge.svg)](https://github.com/kgkjkjkk/dual-mic-lab/actions/runs/51969847338) |
| [Weather comparison](https://github.com/kgkjkjkk/weather-compare-lab) | Offline time alignment and missing values | [![Weather comparison CI](https://github.com/kgkjkjkk/weather-compare-lab/actions/workflows/test.yml/badge.svg)](https://github.com/kgkjkjkk/weather-compare-lab/actions/runs/51969848831) |

### How many cycles does a pipeline save?

In an archived 128-seed simulation with matched memory backpressure, both cores retired 65,861 instructions. The reference core used 1,059,802 cycles and the pipeline used 834,993, a 21.21% reduction in simulated cycles. [Recompute the result](https://github.com/kgkjkjkk/rv32i-pipeline/blob/main/evidence/compare.py) or [replay a separate directed test](https://kgkjkjkk.github.io/#lab).

The original Basys 3 implementation met a 25 MHz target. Board startup and warm-reset evidence is pending.

### What happens when a sensor disconnects?

The acquisition task passes a status and sequence number with every reading. The display and RTU consumer must discard invalid values. The portable code passed seven simulated sensor scenarios and 86,400 simulated polls. The FreeRTOS task layer was cross-compiled and partially linked for Cortex-M4. Final board integration and a physical soak test remain open.

The SmartMist hardware is a design-stage prototype. The public weather example uses synthetic data. The Android application remains private.
