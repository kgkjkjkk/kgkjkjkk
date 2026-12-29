![Xuan · FPGA 与嵌入式系统](banner.svg)

**[作品集与双核回放](https://kgkjkjkk.github.io/#lab)　·　[技术简历](https://kgkjkjkk.github.io/resume.html)　·　[English](https://github.com/kgkjkjkk/kgkjkjkk/blob/main/README.en.md)**

电子信息工程本科，2027 届。求职方向为嵌入式开发、硬件研发与 FPGA 验证。可全职实习或毕业入职，深圳优先。


**硬件设计**　`KiCad` `PCB`　 **数字设计**　`Verilog` `Vivado` `Icarus Verilog`　 **嵌入式**　`C` `STM32` `FreeRTOS`　 **测试**　`Python` `GitHub Actions`

### [STM32F401 四层扩展板 · 交互走线图](https://kgkjkjkk.github.io/#board)

为 NUCLEO-F401RE 设计了 72 × 75 mm 的扩展板。点击板图上的 I²C、I²S 或 ADC，可以沿走线查看传感器、麦克风和模拟输入对应的引脚。

布线检查时发现，J3 和 J4 的 SCL、SDA 顺序相同，电源和地却正好相反。两组接口需要按信号名接线。当前 KiCad 规则下 ERC 和 DRC 均无报错，未连接焊盘为 0。下一步用 1∶1 纸样核对排座位置，再检查底面焊脚净空。尚未投板或上电。

## 源码与自动测试

| 项目 | 可以查看的内容 | 自动测试 |
| --- | --- | --- |
| [RV32I 双核](https://github.com/kgkjkjkk/rv32i-pipeline) | 38 种正常退休指令及两种终止异常 | [![RV32I cores CI](https://github.com/kgkjkjkk/rv32i-pipeline/actions/workflows/rtl.yml/badge.svg)](https://github.com/kgkjkjkk/rv32i-pipeline/actions/runs/52024448824) |
| [STM32 环境监测](https://github.com/kgkjkjkk/stm32f401-env-monitor) | FreeRTOS 移植层、Modbus RTU 与模拟总线 | [![STM32 monitor CI](https://github.com/kgkjkjkk/stm32f401-env-monitor/actions/workflows/test.yml/badge.svg)](https://github.com/kgkjkjkk/stm32f401-env-monitor/actions/runs/52024380349) |
| [SmartMist 四层主控](https://github.com/kgkjkjkk/smartmist-control) | V7.0 设计摘要与独立控制测试 | [![SmartMist board CI](https://github.com/kgkjkjkk/smartmist-control/actions/workflows/test.yml/badge.svg)](https://github.com/kgkjkjkk/smartmist-control/actions/runs/51969850371) |
| [FPGA 串口](https://github.com/kgkjkjkk/fpga-uart-fifo) | 8N1 回环、溢出与错误停止位 | [![UART FIFO CI](https://github.com/kgkjkjkk/fpga-uart-fifo/actions/workflows/test.yml/badge.svg)](https://github.com/kgkjkjkk/fpga-uart-fifo/actions/runs/51969717265) |
| [双麦克风分析](https://github.com/kgkjkjkk/dual-mic-lab) | 合成 PCM 电平差、反相与静音 | [![Dual mic lab CI](https://github.com/kgkjkjkk/dual-mic-lab/actions/workflows/test.yml/badge.svg)](https://github.com/kgkjkjkk/dual-mic-lab/actions/runs/51969847338) |
| [降水概率对照](https://github.com/kgkjkjkk/weather-compare-lab) | 时区对齐与缺报处理，使用模拟数据 | [![Weather comparison CI](https://github.com/kgkjkjkk/weather-compare-lab/actions/workflows/test.yml/badge.svg)](https://github.com/kgkjkjkk/weather-compare-lab/actions/runs/51969848831) |

## 从 128 个种子看流水线性能

相同的内存背压配置下，每颗核执行 65,861 条正常退休指令。参考核用了 1,059,802 周期，流水核用了 834,993 周期，模拟周期减少 **21.21%**。[复算脚本](https://github.com/kgkjkjkk/rv32i-pipeline/blob/main/evidence/compare.py) · [定向程序回放](https://kgkjkjkk.github.io/#lab)

原工程 Basys 3 目标频率 25 MHz，布线后建立裕量 +20.756 ns、保持裕量 +0.023 ns。[时序与资源摘录](https://github.com/kgkjkjkk/rv32i-pipeline/blob/main/evidence/g6-routed.txt) · 实板冷启动与温复位待验证。

<details>
<summary>技术笔记 · 为什么 ADD 和 ADDI 的暂停条件不同？</summary>

## RV32I · 同一个 5，为什么只有一条指令要等？

`Verilog` · `Vivado` · `Basys 3`

假设上一条指令是 `lw x5, 0(x1)`。分别接上下面两条指令，观察译码结果。

| 紧随其后的指令 | 结果 | 原因 |
| --- | --- | --- |
| `add x6, x2, x5` | 暂停一拍 | 第二个源操作数来自刚加载的寄存器 x5 |
| `addi x6, x2, 5` | 直接执行 | 5 是立即数，指令只读取 x2 |

两条指令的第 24 至 20 位都是 `00101`。如果冒险单元只比较这五位，第二条也会被误拦。因此我会先看译码结果，确认指令实际读取哪些寄存器。

![五级流水线预期时序，第四拍暂停译码并插入气泡，第五拍将加载值前递到执行级](pipeline.svg)

图中是 `add` 的预期时序。第四拍检查 PC 和 IF/ID 是否保持、ID/EX 是否插入气泡。第五拍检查 MEM/WB 前递，最后用单周期核的结果核对写回值。

**处理器验证**　[冒险单元](https://github.com/kgkjkjkk/rv32i-pipeline/blob/main/rtl/pipeline/rv32i_hazard_unit.v)已通过[测试台](https://github.com/kgkjkjkk/rv32i-pipeline/blob/main/tb/tb_rv32i_hazard_unit.v)的 2,048 组译码、262,144 组前递与 8,192 组随机测试。

<details>
<summary><strong>复现 Python 示例 · Run the standalone model</strong></summary>

下载 [load_use.py](https://github.com/kgkjkjkk/kgkjkjkk/blob/main/examples/load_use.py)，在文件所在目录运行。只需 Python 3.8 或更高版本。

```sh
python load_use.py
```

```text
PASS: 65,536 generated cases | 2,945 stalls | 62,591 runs
```

模型固定前一条指令为 LW，枚举 32 个目的寄存器、32 个 rs1 编号，以及 32 个 rs2 编号或立即数低五位。它还检查了写入 x0 时不应触发暂停的情况。

*This standalone Python model checks ADD and ADDI after LW. Its case count is separate from the RTL regression.*

</details>

</details>

## STM32 · 断开传感器后如何处理？

采样任务将序号、有效状态和数值写入队列。显示与 Modbus 任务只有在状态有效时才读取温湿度。已通过 7 个传感器模拟场景和 86,400 次模拟轮询，完成 Cortex-M4 目标编译与部分链接。[移植边界](https://github.com/kgkjkjkk/stm32f401-env-monitor/tree/main/port) · [实测计划](https://github.com/kgkjkjkk/stm32f401-env-monitor/blob/main/bench.md)

## 下一阶段

- **FPGA**　采集 Basys 3 启动签名和温复位波形。
- **STM32**　完成板级配置、显示与收发器接入，再进行 24 小时实测。
- **SmartMist**　复核四层主控板，分阶段记录装配、上电与故障保护。

CleanWeather 为自用 Android 项目，公开示例仅演示双源降水对照。更多项目活动见下方 GitHub 贡献图。
