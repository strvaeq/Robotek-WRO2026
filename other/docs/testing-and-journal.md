[🏠 Main page](../../README.md#results)

# 🧪 Test plan, rules check and timeline

**In this page:** [test plan](#testplan) · [rules check](#rules) · [timeline](#journal) · [motor drivers](#motor-drivers)

<a id="testplan"></a>

## 📝 What we still plan to test

1. Measure power again with the motor moving, and the current of the whole car.
2. Check the capacity of the batteries and the servo's supply jumper.
3. Weigh and measure the finished car.
4. Ten full Obstacle rounds in each direction, noting points, time and faults.
5. Adjust the colours with the light of the venue.
6. Test clockwise parking. If it still fails, park only counter-clockwise and say so.

<a id="rules"></a>

## ✅ Rules check

We compared the car and this repository with the WRO 2026 Future Engineers rules. The number is the rule.

| Rule | What it asks | Sami | State |
| --- | --- | --- | :--: |
| 11.1 | At most 300 × 200 mm and 300 mm tall | About 233 × 148 mm; 158 mm tall in the 3D model | 📏 Height to measure with cables |
| 11.2 | At most 1.5 kg | Not weighed yet | 📏 To weigh |
| 11.3–11.5 | Four wheels, one driven axle, one steering motor, no differential or special wheels | Back-wheel drive with one motor, one servo, normal wheels | ✅ |
| 11.6, 11.7 | It drives alone, with no help | One button, then it decides alone | ✅ |
| 11.13 | At most two drive motors | One | ✅ |
| 11.17 | Parts talk only through cables | USB, I²C, GPIO and camera ribbon | ✅ |
| 9.9 | No calibration before Start, nothing that tells the direction | It calibrates after Start and finds the direction | ✅ |
| 11.10 | No Wi-Fi or Bluetooth during rounds | Wi-Fi is only for development. Turn it off with `sudo rfkill block wifi bluetooth` | 📋 Before each check |
| 7 | README of 5000+ characters in English, 3+ commits, photos, a video per challenge, public when asked | README, commits, photos and videos are ready; the repository is still private | 📋 Make public in time |
| 3.3, 3.7 | Own work, no copied control program | Our own control code; drivers from others are credited | ✅ |

<a id="journal"></a>

## 📅 How the work went

| Stage | What happened |
| --- | --- |
| 2024 | Version 1 in cardboard to understand the steering, then acrylic and printed parts |
| 2024–2025 | Printed steering with a stepper motor, then the kit's linkage; Raspberry Pi 4, then Pi 5 and ROS 2 |
| August and September 2026 | Versions 9 to 11: layers, new base, a ring of LEDs, a new motor driver and a battery for the motor |
| October | Tests on the real car. The motor "only worked sometimes": we found two software errors and measured the real wheel angles |
| November: version 12 | Motor and servo on the new control board and one battery for everything |
| November: first rounds | Electrical noise disconnected the USB; the motor moved to port M2. Late camera pictures made us accept slightly older ones |
| November: equal gears | After two crashes we saw that the servo was not obeying, and added the steering detector |
| November: complete rounds | Obstacle rounds with three laps, leaving the space and partly parking; parking alone ended parallel |
| After that | The steering failed again because the servo was badly mounted. We tried new ideas but kept the tested version for the final |

<a id="motor-drivers"></a>

## 🔩 Our motor drivers

* **L298N, then TB6612FNG** (before version 12), wired to the Pi. The L298N stalled at half speed or less; the TB6612FNG moved smoothly from about 35 % and could reverse well.
* **A problem:** the TB6612FNG "only worked sometimes": our program never switched on one of its pins, and one command was ignored. We fixed both and checked with the wheels in the air.
* **Since version 12:** the **RRC Lite** board (motor on port M2). It reads the motor's encoder and holds the speed itself, so our code just asks for metres per second.

📓 [Printable engineering journal (PDF)](../Renkay-engineering-journal.pdf)
