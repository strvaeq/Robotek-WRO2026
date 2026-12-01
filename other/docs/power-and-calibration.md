[🏠 Main page](../../README.md#power)

# 🔋 Power, measurements and calibration

Here is the detail behind [section 7](../../README.md#power) of the main page.

**In this page:** [pin by pin](#pins) · [power calculation](#budget) · [what we measured](#measurements) · [safety](#safety) · [camera and LiDAR geometry](#geometry) · [calibration](#calibration) · [failures](#failures)

<a id="pins"></a>

## 🔌 Connections, pin by pin

**From the battery and the control board:**

| Topic | Details |
| --- | --- |
| Battery → power input (VIN) of the board | 6–14 V, all the energy. |
| Board USB-C power → USB-C of the Raspberry Pi | 5 V, up to 5 A. |
| Board USB data ↔ Raspberry Pi USB | Gyroscope, motor, servo, lights and battery voltage (1 Mbaud). |
| Board motor port **M2** | Drive motor and its encoder. |
| Board port **J4** (channel 1) | Steering servo. The jumper that chooses the servo's supply voltage is **not recorded**. |

**From the Raspberry Pi:**

* USB → LiDAR, through its CP2102 adapter (power, and data at 230400 baud).
* CSI ribbon → camera.
* Pin 1 (3.3 V), pin 3 (SDA) and pin 5 (SCL) → rear sensor VL53L0X (I²C address 0x29).
* Pin 36 (GPIO 16) → Start button.
Both the rear sensor and the button also need a ground pin. Any ground pin of the Pi works; the drawing uses pin 9 for the sensor and pin 34 for the button.

<p align="center"><img src="../../schemes/wiring-diagram.svg" width="90%" alt="Block diagram of the wiring"></p>

**USB names** (checked on the car). So that the ports cannot swap, the board is called `/dev/rrc_lite` (USB `1a86:55d4`, declares 136 mA) and the LiDAR `/dev/ldlidar` (USB `10c4:ea60`, declares 100 mA). That day both were on the same USB controller of the Pi. Earlier they were on different ones, which is safer, because the board moves the motor and the servo.

<a id="budget"></a>

## 🧮 Power calculation

This is a **design estimate**: we take a high value for each part, as if all of them used their maximum at once.

<p align="center"><img src="../media/chart-power-budget.svg" width="94%" alt="Current of the 5 V parts"></p>

**Step 1: the 5 V parts.**

```math
I_{5V} = \underbrace{1.76}_{\text{Pi, full load}} + \underbrace{0.29}_{\text{LiDAR}} + \underbrace{0.25}_{\text{camera}} + \underbrace{0.14}_{\text{board USB}} + \underbrace{0.04}_{\text{rear sensor}} = 2.48\ \text{A}
```

That is about half of the 5 A the board can give.

**Step 2: what the battery gives for them** (we assume the board's regulator is 85 % efficient).

```math
P = \frac{2.48\ \text{A}\times 5\ \text{V}}{0.85} = 14.6\ \text{W} \quad\Rightarrow\quad I = \frac{14.6}{7.4} = 1.97\ \text{A}
```

**Step 3: add the motor and the servo** (current from the battery, typical → worst case):

| Topic | Details |
| --- | --- |
| 5 V parts | 1.5 A → 2.0 A. |
| Motor | 0.65 A → 1.4 A ([maker's data](https://www.hiwonder.com/products/310-dc-gear-encoder-motor): normal and stalled). |
| Servo | 0.3 A → 3.0 A (estimate for a 15 kg·cm servo, from a [similar one](https://www.pololu.com/product/1057/specs)). |
| **Total | About 2.5 A → 6.4 A.** |

**Step 4: how long it lasts,** if a battery holds 1.5 Ah and we use 80 %:

```math
t = \frac{0.8 \times 1.5\ \text{Ah}}{2.5\ \text{A}} = 0.48\ \text{h} \approx 29\ \text{min}
```

> [!WARNING]
> **Two things we still have to check.** The real capacity of our batteries (our notes say 1850 mAh, the seller's picture shows 1500 mAh). And whether the servo is fed from 5 V or directly from the battery: if it is from 5 V, a blocked servo (up to about 3 A) plus the other parts would pass the 5 A limit.

**Where each 5 V number comes from:**

| Topic | Details |
| --- | --- |
| Raspberry Pi 5 at full load, 8.8 W | A [measurement by others](https://raspberry.tips/?p=9083), not an official figure. |
| LiDAR, 290 mA | [seller's documents](https://www.waveshare.com/wiki/D500_LiDAR_Kit). |
| Camera, 250 mA | Community measurements; we found no official figure. |
| Board, 136 mA | What it declares over USB, read on our car. |
| Rear sensor, 40 mA at most | [seller](https://core-electronics.com.au/vl53l0x-time-of-flight-distance-sensor-carrier-with-voltage-regulator-200cm-max.html.md) and the maker's community. |

<a id="measurements"></a>

## 📈 What we measured

**Sami today.** With the Open program running and waiting for Start, and the motor stopped, we listened for 90 s without sending anything.

<p align="center"><img src="../media/chart-power-v12.svg" width="90%" alt="Power measured on the car"></p>

* The Pi used **4.61 W** on average and 7.37 W at most (under the 8.8 W we assumed).
* Its 5 V input averaged 5.04 V, never under 4.99 V, with no low-voltage warnings.
* Battery: 7.50 V.
* LiDAR: **9.91 scans per second**, longest gap 117 ms, about 447 good points of 504.
* Camera: 10.0 pictures per second. Gyroscope: 46.5 readings per second.

This is **not** the use of the whole car: it does not include the USB parts, the losses of the Pi's power chip or the motor moving.

**One battery with the motor moving.** In 10 tests with servo moves and short motor pulses, the Pi's input never went below **4.801 V** (the warning is at about 4.63 V). They used our earlier motor driver.

<p align="center"><img src="../media/chart-power-logs.svg" width="90%" alt="The Pi's voltage in ten tests"></p>

The raw data is in [`power-logs`](../power-logs/README.md). **Still to measure:** the current of the whole car during a round.

<a id="safety"></a>

## 🛡️ Safety, switching on and charging

> [!CAUTION]
> The car has **no fuse** yet. A fuse next to the battery is the first improvement we would make.

* **The board protects** against reversed polarity, too much current and heat. The battery connects only to it.
* **Switching off:** the board's switch only cuts the motor. To cut all power, unplug the battery.
* **Switching on:** plugging the battery starts the board, which powers the Pi. The first time, put the car on supports. Wait for the green lights and press Start.
* **Low battery:** the board switches off under 6 V, which also damages the battery. The car warns at 6.8 V and we keep a charged spare.
* **Charging:** only with a charger for two lithium cells in series, on something that cannot burn, never alone.
* **Motor stall:** it overheated once while pushing a wall. Now the code limits it and uses short recovery moves.

<a id="geometry"></a>

## 📐 Camera and LiDAR geometry

Walls and signs are 100 mm tall. The camera is at $h = 142$ mm, tilted $8^\circ$ down. With about 102° from side to side, it sees this much from top to bottom:

```math
V = 2\arctan\!\left(\tan\frac{102^\circ}{2}\cdot\frac{576}{1024}\right) \approx 69.6^\circ
```

So the closest floor it can see is at:

```math
d = \frac{142}{\tan\left(8^\circ + 69.6^\circ/2\right)} \approx 153\ \text{mm}
```

The LiDAR's laser is 30 mm above the floor. A tilt $\varepsilon$ moves it by $D\tan\varepsilon$: at 3°, 52 mm at 1 m (still on the wall) but 105 mm at 2 m. That is why it must be level.

<a id="calibration"></a>

## 🎯 How we calibrate

| Topic | Details |
| --- | --- |
| **Gyroscope error** | Measured **after Start**, during 0.3 s, because the rules do not allow it before (`mission.py`). |
| **Steering** | We drive circles and measure them (`tools/steer_calibration.py`); the radius gives the real wheel angle. Saved as `wheel_table_*` in `robot.yaml`. |
| **Speed** | Runs along a wall measured with the LiDAR (`motor_rps_per_mps` in `robot.yaml`). |
| **Camera angles** | A sign on each side of the car, compared with the LiDAR; its height comes from the 3D model. Saved in `car.py` and `car_picam*.yaml`. |
| **Colours** | Adjusted on the real field (`red_hsv`, `green_hsv`). A minimum value avoids confusing the orange floor lines. |
| **Rear sensor** | We compared it with a ruler. At raw readings of 10, 20, 30, 40, 50, 85, 170 and 420 mm it showed 70, 75, 77, 83, 96, 138, 231 and 476 mm; `rear_range.py` corrects it. It is good to about ±1 cm between 1 and 4 cm, and about ±5 mm from 5 cm. |
| **LiDAR position** | From the 3D model and a caliper (`car.py`). |

<a id="failures"></a>

## 🧯 What failed and what we did

| Topic | Details |
| --- | --- |
| **The USB switched off from electrical noise** | Fixed port names, and the board's program reconnects every 3 s. |
| **Late camera pictures** (48 stops in one run) | We accept pictures up to 0.8 s old. |
| **The camera stopped** during a round | After 1.5 s without it, the car goes on with the colours it remembers. |
| **The servo did not obey** | `steer_watch.py` stops for 0.6 s with the wheels centred, and we fixed the mounting. |
| **The motor stalled and overheated** pushing a wall | Motor limit, short recovery moves and distance checks. |
| **The LiDAR loses close objects** (under 0.12 m) | Leaving the parking space, "no reading on one side" is treated as a close wall. |
| **Light changed the colours** | We adjust them again at the venue. |
| **Not seen yet** | The battery voltage dropping during a long motor stall. We have not tested it. |
