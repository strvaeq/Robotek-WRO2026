[🏠 Main page](../../README.md#results) · [📦 Other material](../README.md)

# 🧾 Where our numbers come from

Here we explain, in short, **how each important result was obtained and what proof we keep**.

**In this page:** [real car](#car) · [Open tests](#open) · [Obstacle tests](#obstacle) · [parking](#parking) · [steering detector](#steering) · [the full records](#history)

<a id="car"></a>

## 🚗 Rounds on the real car

None of them had an official judge. Each folder in [`rounds`](rounds) has two files: `events.jsonl`, with what the car did and when, and `params.yaml`, with its settings. The times are measured by the car, from Start.

**Three laps, starting in the lane** · [events](rounds/2026-11-12_0002_three-laps/events.jsonl) · [settings](rounds/2026-11-12_0002_three-laps/params.yaml)<br>
Finished in **107.1 s**. Laps: 36.2, 33.1 and 33.8 s. Our coach called it a perfect round.

**From the parking space, three laps and parking** · [events](rounds/2026-11-12_0122_full-round/events.jsonl) · [settings](rounds/2026-11-12_0122_full-round/params.yaml)<br>
Finished in **105.9 s**. Laps: 34.3 (with the way out of the space), 26.8 and 25.1 s. The car recorded 19 of 19 signs passed on the correct side. It had to reverse 5 times and ended **partly** parked, at 29°. Our charts of a real round come from this file.

**Parking only, counter-clockwise** · [events](rounds/2026-11-12_0239_parking-only/events.jsonl) · [settings](rounds/2026-11-12_0239_parking-only/params.yaml)<br>
With the final small moves, the car ended **parallel inside the space** (20.3 s), according to our coach. It was not measured with a ruler.

**Clockwise parking** failed: the car's position along the straight was wrong by 20 to 30 cm.

**Open, three laps** : **30.9 s**.

> [!NOTE]
> **We have no log file of the 30.9 s Open round.** It is written down in two places: in the notes at the top of the Open settings file ([`car_picam.yaml`](../../src/OPEN_CHALLENGE/robotek_open/config/car_picam.yaml)), and in the message of the code change that saved those settings (`robotek-learn`, `4278925`). We plan to repeat it and save the log.

<a id="open"></a>

## 🔓 Open: simulation tests

**How:** our simulation lab, with the 16 inner-wall layouts of the rules in both directions, our latest car model, and several sets of sensor errors. In the "gap" tests, the simulated LiDAR skips data as we measured on the car. A round counted as good if it did the three laps without contact and stopped in the right section. Differences of about 4 points between tests can be chance.

| Topic | Details |
| --- | --- |
| **Correcting the gyroscope with the inner wall** (gyroscope reading 94 %, complete LiDAR) | Without it 0 of 320; with it 320 of 320. |
| **Knowing that the inner wall ended** (with gaps) | Only "the side is open", 45 % without contact (and 3 s slower with complete data); only "looking ahead", 5 %. |
| **Asking for 1 scan instead of 2** | 80 % with gaps, but 94 % instead of 100 % without them. |
| **Not slowing before corners** | 39 % without contact with gaps, against about 79 %. |
| **Measuring distance** (9 starting places) | "speed × time", 730 of 864; the front wall, 2590 of 2592; a method that compares scans, 2591 of 2592. |
| **Braking completely at the end** | 2576 of 2592 good rounds. |

**Repeated later** with the same tools on a development copy of the Open: with complete data, 160 of 160; with gaps, 229 of 320 without contact (219 correct), **lower** than the 75–80 % first recorded.

<a id="obstacle"></a>

## 🚨 Obstacle: simulation tests

**How:** each idea was added switched off and tried alone: 200 rounds with parking (50 sign layouts, both directions, two sets of sensor errors), with the car model of that date.

| Topic | Details |
| --- | --- |
| **Starting version** | 145 correct of 200. |
| **Choosing corner paths by simulating them** | 149. |
| **The version we adopted** (simulated corners, slowing in tight ones and a shorter front limit) | **156**; on new sets of errors, 155 against 149 for the starting version. |
| **Driving faster once the signs are known** (without parking, of 300) | 261, 252 and 240, against 265. Rejected. |
| **Two fixed lanes** (without parking, of 300) | 239 and 224, against 265. Rejected. |
| **A guard based on the map** | 126. Rejected. |

**With a later car model** (without injected faults): **195 of 200** correct without parking (123.5 s on average) and **127 of 200** with parking (159.5 s).

**With the code of this repository**: 100 of 100 without parking and 88 of 100 with parking. The commands to repeat it are in the [simulation guide](../../src/robotek_evaluation/README.md).

<a id="parking"></a>

## 🅿️ Two ways of parking

**How:** simulation of parking only, 200 attempts, with an earlier car model. The simulated judge asked for the car to be fully inside and parallel.

* **Each move ends on a sensor:** 195 of 200.
* **Planned short moves:** 35 of 200.

<a id="steering"></a>

## 🛞 The steering detector

In two crashes, the car asked for a full turn and the gyroscope showed almost none. In simulation, **without** faults the detector changed no round (195 of 200). With two kinds of simulated steering fault, correct rounds went from **86 to 99** and from **110 to 132** of 200. These two figures come from the message of the code change that added the detector; a later note of that night gives 135 instead of 132, after another adjustment.

<a id="history"></a>

## 🗃️ The full records

Our complete work records (thousands of files, mostly in Spanish) are not part of this repository, so that it is easier to read. This page keeps the proof behind each result.
