[🏠 Main page](../../README.md#power-source)

# 🔌 Raw power measurements

These files are the data behind our power numbers.

## Sami today

The car was on, with everything for the Open running and waiting for Start, **motor stopped**. We only listened: we sent nothing to the car.

* [Measurements over time](v12/20261125-waiting-for-start.csv): the Pi's 5 V input, the power it used and low-voltage warnings.
* [Summary](v12/20261125-summary.txt): sensor rates, battery voltage and power.

## One battery, motor moving

These tests used the **earlier** motor driver. Each file has the columns `t` (time), `source` (`pi_5v`, `battery_v` or `throttled`) and `value`.

[1](20261008T024553Z.csv) · [2](20261008T024731Z.csv) · [3](20261008T025440Z.csv) · [4](20261008T025858Z.csv) · [5](20261008T030021Z.csv) · [6](20261008T031004Z.csv) · [7](20261008T031315Z.csv) · [8](20261008T031822Z.csv) · [9](20261008T031950Z.csv) · [10](20261008T033340Z.csv)
