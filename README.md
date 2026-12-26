# Xuan · 嵌入式与 FPGA

电子信息工程本科，2027 届。寻找嵌入式开发、FPGA 设计与验证实习或全职机会，深圳优先。

*Electronics and Information Engineering, Class of 2027. Open to internships and full-time roles in embedded systems and FPGA verification.*

## RV32I 处理器 · Verilog / Vivado / Basys 3

我用单周期核的执行结果对照五级流水线核，重点检查前递、暂停和冲刷。最容易看出暂停逻辑是否正确的，是下面两条连续指令。

```asm
lw  x5, 0(x1)
add x6, x5, x2
```

![五级流水线设计示意，第四拍暂停译码并向执行级插入气泡，第五拍从 MEM/WB 前递加载值](pipeline.svg)

在这套设计中，第四拍结束时才拿到加载值。我会在波形中检查 PC 和 IF/ID 是否保持、ID/EX 是否插入气泡。第五拍再看加法器是否从 MEM/WB 拿到新的 `x5`，最后核对 `x6` 的写回值。上图展示预期时序。

**进度**　阶段性行为仿真已通过，load-use 冒险回归覆盖 2,048 组输入。实现后时序和 Basys 3 上板结果待核验。

*The load-use regression covers 2,048 input combinations. Post-implementation timing and board results still need verification.*

## STM32 环境监测 · C / NUCLEO-F401RE

正在搭建温湿度与气压采集原型，计划通过 I²C 连接 AHT20、BMP280 和 SSD1306，用 UART 记录每轮采样的读数与错误状态。

| 待测场景 | 如何判断通过 |
| --- | --- |
| 正常采样 | 同一采样周期内，OLED 与串口读数按相同精度显示时一致 |
| 传感器断开 | 超时后串口报告错误，屏幕标记旧数据失效 |
| 恢复连接 | 无需手动复位即可重新采样，首个有效样本到达后清除错误 |

*Prototype in progress. Hardware tests will check display consistency, timeout handling and recovery after reconnection.*

## Android 天气应用 · CleanWeather

为日常通勤做的自用应用。可以查看逐小时温度曲线、对照两个来源的降水概率，或从桌面组件查看天气。我在手机上测试过定位、空气质量显示和后台刷新。

*Personal Android weather app with hourly temperature trends, two precipitation forecasts and a home-screen widget.*
