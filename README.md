# Xuan · FPGA 与嵌入式开发

电子信息工程本科 · 2027 届 · 深圳优先 · 可全职实习或毕业入职

*Electronics and Information Engineering ’27 · Open to internships and graduate roles in FPGA verification and embedded development.*

| 项目 | 我关注的问题 | 进度 |
| :--- | :--- | :--- |
| [RV32I 五级流水线](https://github.com/kgkjkjkk/rv32i-pipeline) | 哪些指令需要暂停一拍？ | [冒险单元回归通过](https://github.com/kgkjkjkk/rv32i-pipeline/actions/runs/51967839934) |
| [STM32 环境监测](https://github.com/kgkjkjkk/stm32f401-env-monitor) | 传感器掉线后，怎样避免显示过期读数？ | [7 项模拟测试通过](https://github.com/kgkjkjkk/stm32f401-env-monitor/actions/runs/51968010492) |
| CleanWeather | 怎样对照两个来源的逐小时降水概率？ | 已做真机测试 |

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

**处理器验证**　[冒险单元](https://github.com/kgkjkjkk/rv32i-pipeline/blob/main/rtl/pipeline/rv32i_hazard_unit.v)已通过[测试台](https://github.com/kgkjkjkk/rv32i-pipeline/blob/main/tb/tb_rv32i_hazard_unit.v)的 2,048 组译码、262,144 组前递与 8,192 组随机测试。实现后时序与 Basys 3 上板结果待核验。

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

## STM32 · 传感器断开后，屏幕应该显示什么？

`C` · `NUCLEO-F401RE` · `I²C` · `UART`

[AHT20 采集模块](https://github.com/kgkjkjkk/stm32f401-env-monitor/blob/main/monitor.c)每轮都返回新的采样编号和状态。只有状态为 `OK` 时，应用才使用温湿度数值。核心代码已通过 Cortex-M4 目标编译，[模拟总线测试](https://github.com/kgkjkjkk/stm32f401-env-monitor/blob/main/test.c)覆盖超时、坏帧与恢复。HAL 联编、实板采样、BMP280、OLED 与 UART 集成仍待完成。

| 待测场景 | 验收标准 |
| --- | --- |
| 正常采样 | 对照同一采样编号，屏幕与串口读数按相同精度显示时一致 |
| 传感器断开 | 通信超时后，串口报告错误，屏幕标记旧读数失效 |
| 恢复连接 | 无需手动复位，收到首个有效样本后清除错误并刷新屏幕 |

*Prototype in progress. Hardware tests will cover display consistency, timeout handling and recovery after reconnection.*

## CleanWeather · 通勤天气应用

我为日常通勤做了一款 Android 应用，可以对照两个来源的降水概率、查看逐小时温度曲线，也可以从桌面组件查看天气。已在手机上检查定位、空气质量显示和后台刷新。

*Personal Android weather app with hourly temperature trends, two precipitation forecasts and a home-screen widget.*
