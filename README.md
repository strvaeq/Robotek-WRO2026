# Renkay - WRO 2026 Future Engineers<img width="50" alt="robotek" src="https://github.com/user-attachments/assets/bffadef9-b0aa-4810-93ff-13db445ac044" /><img src="https://em-content.zobj.net/source/apple/325/flag-peru_1f1f5-1f1ea.png" alt="Peru Flag" width="30" />

<p align="center">
  <img src="https://github.com/user-attachments/assets/3ece1ba0-2d79-45b8-8d2e-a477b1c48dd1" alt="Banner Renkay" width="100%">
</p>

[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/robotekperu/)
[![YouTube](https://img.shields.io/badge/YouTube-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://www.youtube.com/@Robotekperu)
[![Facebook](https://img.shields.io/badge/Facebook-1877F2?style=for-the-badge&logo=facebook&logoColor=white)](https://www.facebook.com/p/Robotek-Per%C3%BA-61566493439700/)

**Welcome! 🐨✨**

We are Renkay, a team of three students participating at the 2026 World Robot Olympiad! This GitHub repository contains the documentation, code, and full development journey of our autonomous vehicle, designed and built to compete in the Future Engineers Challenge.

<br>

> [!NOTE]
> 🤔 Why is our team named *Renkay*?<br><br>
> The name *Renkay* is inspired by three words that define our team: resilience, minka, and wiñay. "**Resilience**" represents our determination to never give up; "**minka**", an ancestral tradition of working together for a common purpose, reflects our belief that the best ideas are built through collaboration; and wiñay, which means "to grow", symbolizes our commitment to continuous learning and improvement. Together, these words represent who we are as a team, and guide every step of our robotics journey.

<br>

---

<a id="contents"></a>

# 📮 Table of Contents

1. [About the Competition](#about)
   - [World Robot Olympiad](#world-robot-olympiad)
   - [Future Engineers Category](#future-engineers)
   - [Challenges Overview](#challenges)
2. [Repository Structure](#folders)
   - [Versions and release notes](#releases)
3. [Meet the Team!](#team)
4. [Meet Sami](#sami)
   - [Sami from every side](#sami-sides)
   - [Sami piece by piece](#sami-views)
   - [How the systems work together](#systems)
5. [Our Story: From a Sketch to Sami](#evolution)
6. [System Setup](#software)
   - [Operating Environment Overview](#environment)
   - [Robot Operating System (ROS 2)](#ros)
   - [Ubuntu](#ubuntu)
   - [Raspberry Pi 5](#raspberry)
   - [How to run our code](#run)
7. [Mobility Management](#mobility)
   - [Chassis](#chassis)
   - [Steering System (Ackermann)](#steering)
   - [Motor and Drivetrain](#drive)
   - [Camera Mount](#camera-mount)
   - [3D Design and Printed Parts](#parts)
     - [The whole car in 3D](#cad-car) · [The pieces apart](#cad-exploded) · [Part by part](#cad-parts)
8. [Power & Sense Management](#power)
   - [Power Source](#power-source)
   - [Sensors](#sensors)
     - [LiDAR](#sensor-lidar) · [Camera](#sensor-camera) · [Where each one goes](#placement)
   - [Bill of Materials (BOM)](#bom)
   - [Wiring Diagram](#wiring)
   - [Calibration](#calibration)
   - [What failed and what we did](#failures)
9. [Obstacle Management](#driving)
   - [How the program works](#nodes)
   - [Open Challenge](#open-logic)
   - [Obstacle Challenge](#obstacle-logic)
10. [Assembly Instructions](#assembly)
11. [Testing and Results](#results)
12. [Performance Videos](#videos)

---

<p align="center"><img src="https://img.shields.io/badge/01-ABOUT_THE_COMPETITION-6d28d9?style=for-the-badge&labelColor=2e1065" height="46" alt="Section 1: About The Competition"></p>

<a id="about"></a>

## 1. About the Competition
<a id="world-robot-olympiad"></a>
### **<ins>World Robot Olympiad (WRO)</ins>**
The **World Robot Olympiad (WRO)** is a global robotics competition which brings together students to develop their creativity, engineering, and problem-solving skills. The competition offers four categories with different challenges.

<a id="future-engineers"></a>
### **<ins>Future Engineers Category</ins>**
We participate in the **Future Engineers category**, designed for students aged 14–22. In this category, teams design and build an autonomous vehicle using freely chosen hardware and software. It focuses on autonomous driving, requiring the vehicle to navigate a track and respond to changing conditions.

<a id="challenges"></a>
### <ins>Challenges Overview</ins>

<p align="left">
  <a href="https://wro-association.org/wp-content/uploads/WRO-2026-Future-Engineers-Self-Driving-Cars-General-Rules.pdf">
    <img src="https://img.shields.io/badge/WRO_2026-General_%26_Game_Rules-7656B5?style=for-the-badge&logo=readthedocs&logoColor=white" alt="WRO 2026 General and Game Rules"/>
  </a>
</p>

<table width="100%">
  <tr>
    <td align="center" width="50%">
      <h3>🔓 Open Challenge</h3>
    </td>
    <td align="center" width="50%">
      <h3>🚨 Obstacle Challenge</h3>
    </td>
  </tr>
  <tr>
    <td align="center">
      <img width="450" alt="Open Challenge" src="https://github.com/user-attachments/assets/12f33ba1-abec-4bde-bc38-012350ff9191"/>
    </td>
    <td align="center">
      <img width="450" alt="Obstacle Challenge" src="https://github.com/user-attachments/assets/81ab2bdf-1634-4318-bfc4-1e2dc6f8fbba"/>
    </td>
  </tr>
  <tr>
    <td valign="top">
      The vehicle must autonomously complete three laps, adapting to different track configurations and driving directions.
      <br><br>
      <b>Key objectives:</b>
      <ul>
        <li>Autonomous navigation</li>
        <li>Track layout adaptation</li>
        <li>Accurate steering and speed control</li>
      </ul>
    </td>
    <td valign="top">
      The vehicle must complete three laps, navigating around red and green traffic signs according to the game rules, followed by a parallel parking maneuver.
      <br><br>
      <b>Key objectives:</b>
      <ul>
        <li>Obstacle detection and avoidance</li>
        <li>Color recognition</li>
        <li>Autonomous parallel parking</li>
      </ul>
    </td>
  </tr>
</table>


> [!IMPORTANT]
> In both challenges we press **Start** once. After that, nobody touches the car.

<p align="right"><a href="#contents">⬆️ Back to contents</a></p>

---

<p align="center"><img src="https://img.shields.io/badge/02-REPOSITORY_STRUCTURE-6d28d9?style=for-the-badge&labelColor=2e1065" height="46" alt="Section 2: Repository Structure"></p>

<a id="folders"></a>
<a id="map"></a>

## 2. Repository Structure

| Folder | What you will find |
| --- | --- |
| 💻 [`src`](src/README.md) | The code of the car, with one guide for each challenge |
| 🧰 [`tools`](tools/README.md) | The commands to set up the car and start a round |
| 🖨️ [`models`](models/README.md) | The 3D files of our parts |
| 🔌 [`schemes`](schemes/README.md) | Wiring and other diagrams |
| 📸 [`v-photos`](v-photos/README.md) | Photos of the car |
| 🧑‍🤝‍🧑 [`t-photos`](t-photos/README.md) | Photos of our team |
| 🎬 [`videos`](videos/README.md) | Videos |
| 📦 [`other`](other/README.md) | Extra documents and the proof of our results |

<a id="releases"></a>

### 🏷️ Versions and release notes

The car's history, version by version, is in [our story](#evolution). In this repository, each commit message says what changed:

| Stage | What it brought |
| --- | --- |
| Earlier commits (from August) | The documentation of our earlier work |
| Version 12 | The software, 3D models, diagrams, photos, test evidence and guides of Sami today, added step by step |

The folders at the top follow the structure that WRO asks for (`src`, `schemes`, `models`, `v-photos`, `t-photos`, `videos`, `other`), plus `tools` with the commands to run the car.

<p align="right"><a href="#contents">⬆️ Back to contents</a></p>

---

<p align="center"><img src="https://img.shields.io/badge/03-MEET_THE_TEAM-6d28d9?style=for-the-badge&labelColor=2e1065" height="46" alt="Section 3: Meet The Team"></p>

<a id="team"></a>

## 3. Meet the Team!

<p align="center"><img src="t-photos/team-official.jpg" width="75%" alt="Team Renkay on the field"></p>

<table width="100%">
  <tr>
    <td width="30%" align="center"><img src="https://github.com/user-attachments/assets/02202969-ddd2-48c0-a2f9-5b149c6e22a7" width="230" alt="Isabella Gonzales"></td>
    <td width="70%">
      <h3>Isabella Gonzales 🌟</h3>
      Hello! My name is Isabella, I'm 17 years old, and I love robotics. I founded Robotek Perú, a club where students can learn robotics and join competitions, and this is my third time at the WRO. My favorite hobbies are singing with my choir, practicing taekwondo, and art.
      <br><br>📧 <a href="mailto:isabellamilagros842@gmail.com">isabellamilagros842@gmail.com</a>
    </td>
  </tr>
</table>

<table width="100%">
  <tr>
    <td width="70%">
      <h3>Rodrigo Osorio 6️⃣7️⃣</h3>
      Hi! I'm Rodrigo, I'm 16, and I love exploring anything that sparks my curiosity. This is my third time competing in the WRO, after participating in RoboMission Junior in 2024 and 2025. Besides robotics, I enjoy the humanities, especially philosophy, because I love questioning things and discovering new perspectives. I'm excited to see what this season brings!
      <br><br>📧 <a href="mailto:rod10peru@gmail.com">rod10peru@gmail.com</a>
    </td>
    <td width="30%" align="center"><img src="https://github.com/user-attachments/assets/937a89d1-3184-4516-85d0-34cc25caaf56" width="230" alt="Rodrigo Osorio"></td>
  </tr>
</table>

<table width="100%">
  <tr>
    <td width="30%" align="center"><img src="https://github.com/user-attachments/assets/c8f11a6f-a050-47ac-b708-ce78d3886dc3" width="230" alt="Valeria Hurtado"></td>
    <td width="70%">
      <h3>Valeria Hurtado 🎷🐛</h3>
      Hellooo! My name is Valeria and I’m 17 years old. I’m curious about science, technology, and how things work, which is what got me into robotics. This is my first time participating in the WRO, and I’m excited to figure things out along the way. Outside robotics, I enjoy baking, cycling, and designing things on Canva.
      <br><br>📧 <a href="mailto:valeria.hurtado.delarosa@outlook.com">valeria.hurtado.delarosa@outlook.com</a>
    </td>
  </tr>
</table>

<details>
<summary><b>Our funny team photo 😸</b></summary>
<p align="center"><img src="t-photos/team-funny.jpg" width="50%" alt="Funny team photo"></p>
</details>

<p align="right"><a href="#contents">⬆️ Back to contents</a></p>

---

<p align="center"><img src="https://img.shields.io/badge/04-MEET_SAMI-6d28d9?style=for-the-badge&labelColor=2e1065" height="46" alt="Section 4: Meet Sami"></p>

<a id="sami"></a>

## 4. Meet Sami

<p align="center"><img src="v-photos/version-12/sami-version-12.jpg" alt="Sami, version 12" width="75%"></p>

This is our car, **Sami**, the result of multiple versions and modifications since 2024. We have been studying, learning, and testing different methods to improve our car. It has been an interesting and challenging journey in robotics, but every effort was worth it!

### **<ins>General Description of the Car</ins>**

Our autonomous vehicle is built to take on both the Open and Obstacle Challenges in the Future Engineers competition. To achieve this, Sami combines different mechanical, electronic, and software systems.

| System | In simple words |
| --- | --- |
| ⚙️ **Mechanics** | A chassis we designed and 3D-printed, front wheels that steer like a real car, and one motor that drives the back wheels |
| 📡 **LiDAR** | Measures how far the walls and signs are |
| 📷 **Camera** | Sees the colour of the signs and of the lines on the floor |
| 🧠 **Brain** | A Raspberry Pi 5 with Ubuntu and ROS 2, running our code in Python |
| 🔋 **Energy** | One 7.4 V battery for the whole car |
| 📏 **Size** | About 233 mm long and 148 mm wide. In our 3D model it is 158 mm tall; we still need to weigh the finished car and measure it with its cables |

<a id="sami-sides"></a>

### Sami from every side

Here are the front, the back and the top. The other three sides come right after, with the name of each part.

<p align="center"><img src="v-photos/version-12/sami-front-back-top.png" width="100%" alt="Sami from the front, the back and the top"></p>

<a id="sami-views"></a>

### Sami piece by piece 🔎

<p align="center"><img src="v-photos/version-12/sami-parts-map.png" width="100%" alt="The parts of Sami numbered on its left side, right side and bottom"></p>

> [!NOTE]
> 📸 More photos are in [`v-photos`](v-photos/README.md). To see Sami in 3D, go to [3D design and printed parts](#parts).

<a id="systems"></a>

### 🔗 How Sami's systems work together

In a car, no part works alone. When we changed one, others changed too. These three links shaped Sami:

```mermaid
flowchart LR
  A["LiDAR placed low"] --> B["The body hides<br/>what is behind"] --> C["We added a<br/>rear sensor"]
  D["One battery"] --> E["Motor and computer<br/>share it"] --> F["We limit the motor and<br/>warn when it is low"]
  G["The car cannot<br/>turn sharply"] --> H["It has no room to<br/>react at the last moment"] --> I["It plans its<br/>path ahead"]
```

**Our limits (constraints):** three minutes per round, a car of at most 300 × 200 mm and 1.5 kg, no calibration before Start, no Wi-Fi during a round, a motor with a minimum speed and one small computer for everything.

Each section below ends its decisions with **⚖️ Why this and not that** and its dangers with **Risk** boxes.

<p align="right"><a href="#contents">⬆️ Back to contents</a></p>

---

<p align="center"><img src="https://img.shields.io/badge/05-OUR_STORY-6d28d9?style=for-the-badge&labelColor=2e1065" height="46" alt="Section 5: Our Story"></p>

<a id="evolution"></a>
<a id="versions"></a>

## 5. Our Story: From a Sketch to Sami

Our vehicle has gone through **12 versions** (and since we are always improving, there are still more to come). It all started with a cardboard prototype, then moved on to acrylic and metal chassis designs, and later, we made personalized adjustments to a HiWonder kit. Along the way, we also experimented with different wheel designs, repositioned components, tested sensors like LiDAR, and finally adopted a new operating environment with ROS and Ubuntu.

<table>  
  <tr>
    <th width="10%">Version</th>
    <th width="40%">Car Photo</th>
    <th width="50%">Description</th>
  </tr>
  
  <!-- Version 1 -->
  <tr>
    <td align="center"><i>Version N°1</i></td>
    <td align="center">
      <img src="https://github.com/user-attachments/assets/88cb9f71-715d-41d5-8dcd-54870af7fa87" width="330"height="230"/>
    </td>
    <td>
      We built a cardboard prototype to test and understand the Ackermann steering system and wheel movement. This served as a reference to learn about the placement of components and systems.<br><br>
      <a href="v-photos/vehicle-versions/README.md#version-1">➡️ See more photos 🚗</a>
    </td>
  </tr>

  <!-- Version 2 -->
  <tr>
    <td align="center"><i>Version N°2</i></td>
    <td align="center"><img src="https://github.com/user-attachments/assets/14afa30d-317e-43f8-b6ef-d63897212c88" width="330" height="230"/>
    </td>
    <td>
      <br>We cut and incorporated an acrylic chassis and designed/3D-printed housing pieces for the camera, Ackermann system, and other components. The Ackermann used a stepper motor, and to perceive its surroundings, the car relied on infrared sensors and a webcam. 
      <br><br>The main controllers were a Raspberry Pi 4 and an Arduino Nano, powered by a power bank and lithium batteries. The car’s movement was driven by a single motor.<br><br> 
      <a href="v-photos/vehicle-versions/README.md#version-2">➡️ See more photos 🚗</a><br><br>
    </td>
  </tr>

  <!-- Version 3 -->
  <tr>
    <td align="center"><i>Version N°3</i></td>
    <td align="center"><img src="https://github.com/user-attachments/assets/5299a922-0fb3-43a8-9a32-9bdbc77225d7" width="330" height="230"/>
    </td>
    <td>
      <br> We replaced the power bank with a smaller one, adjusted component placement into a two-level car system, and installed new wheels. Lithium batteries were replaced with higher-current ones, and the infrared sensors were moved to the front, so the vehicle could make more precise turns.<br><br>
      <a href="v-photos/vehicle-versions/README.md#version-3">➡️ See more photos 🚗</a><br><br>
    </td>
  </tr>

  <!-- Version 4 -->
  <tr>
    <td align="center"><i>Version N°4</i></td>
    <td align="center"><img src="https://github.com/user-attachments/assets/80568426-a136-48a6-b219-9c05dd3e2584" width="330" height="230"/>
    </td>
    <td>
    <br> We upgraded the chassis to a modified HiWonder Kit and replaced the infrared sensors with a LiDAR for more accurate obstacle detection. The webcam was also switched to a monocular camera. The original car motor was replaced by two encoder motors, adapted with gears to drive a single wheel in compliance with competition guidelines.<br><br>

For the Ackermann steering, we replaced the stepper motor with a servomotor. On top of that, we moved away from the Arduino Nano and began implementing the ROS framework.<br><br>
<a href="v-photos/vehicle-versions/README.md#version-4">➡️ See more photos 🚗</a><br><br>
    </td>
  </tr>

  <!-- Version 5 -->
  <tr>
    <td align="center"><i>Version N°5</i></td>
    <td align="center"><img src="https://github.com/user-attachments/assets/fe6757a1-3fe5-4b12-b856-bedcc28a5b50" width="330" height="230"/>
    </td>
    <td>
      <br>Our main improvement was the chassis. We joined the two bases by drilling them together and carefully organized the components with the Raspberry Pi inside. The LiDAR was placed on top so nothing would block its view, and we also completed and installed the camera housing.<br><br>
      <a href="v-photos/vehicle-versions/README.md#version-5">➡️ See more photos 🚗</a><br><br>
    </td>
  </tr>

  <!-- Version 6 -->
  <tr>
    <td align="center"><i>Version N°6</i></td>
    <td align="center"><img src="https://github.com/user-attachments/assets/7e483e4c-2f35-48e9-8125-00a2123f06a2" width="330" height="230"/>
    </td>
    <td>
      <br> Wheels were changed to adjust the car’s height so the Lidar could detect walls within the 10 cm range (previously it was too high and failed). The housing material was upgraded from PLA to polycarbonate for greater resistance, and the Open Challenge (autonomous 3 rounds driving) was completed.<br><br>
      <a href="v-photos/vehicle-versions/README.md#version-6">➡️ See more photos 🚗</a><br><br>
    </td>
  </tr>

  <!-- Version 7 -->
  <tr>
    <td align="center"><i>Version N°7</i></td>
    <td align="center"><img src="https://github.com/user-attachments/assets/105155b6-ddb2-4885-aa63-7e07f1468315" width="330" height="230"/>
    </td>
    <td>
      <br> Using our HiWonder kit as the base, we designed and cut a completely new, smaller chassis with personalized mounting holes for all components, new housing pieces were created, and the two-motor system was replaced by a single motor in a gear system.<br><br>
    We also moved from a two-level structure to a single-level layout, placing all the components on the same surface to give the Raspberry Pi better airflow and easier access. The car successfully detected and avoided the first traffic signs.<br><br>
      <a href="v-photos/vehicle-versions/README.md#version-7">➡️ See more photos 🚗</a><br><br>
    </td>
  </tr>

  <!-- Version 8 -->
  <tr>
    <td align="center"><i>Version N°8</i></td>
    <td align="center"><img src="https://github.com/user-attachments/assets/5d66a0cd-a12c-4155-ae6f-aa4655cf6e0e" width="330" height="250"/>
    </td>
    <td>
      <br> <b>Car dimensions:</b> 15 x 23 cm <br><br>
      We 3D-printed new, slimmer front wheels because the original ones stuck out too much from the chassis. A custom housing was also printed for the batteries, and most importantly, the Ackermann steering servo was mounted vertically to save space and allow for a wider turning angle.<br><br>
During previous testing, we realized the LiDAR was struggling to properly detect the walls of the field, so we 3D-printed and implemented a small angled mount to give it a slight tilt.<br><br>
      <a href="v-photos/vehicle-versions/README.md#version-8">➡️ See more photos 🚗</a><br><br>
    </td>
  </tr>

<!-- Version 9 -->
  <tr>
    <td align="center"><i>Version N°9</i></td>
    <td align="center"><img src="https://github.com/user-attachments/assets/312c2e7e-4638-4917-b54a-fff2bb1a2965" width="330" height="450"/>
    </td>
    <td>
      <br> <b>Car dimensions:</b> 15 x 20 cm <br><br>
In this version, the components were arranged more efficiently to save space. We added a custom housing for the batteries, placed the Pi5 controller on top, and mounted the Raspberry above it, creating a layered system.<br><br> 
A new chassis base was printed in MDF, and the Ackermann was moved slightly because, in the previous version, the rack was colliding with the servo. To improve traction, we added a groove to the wheels and printed small cylinders between them to prevent contact with the screws. With these adjustments, the robot managed to complete a lap in <b>20 seconds</b>.<br><br>
      <a href="v-photos/vehicle-versions/README.md#version-9">➡️ See more photos 🚗</a><br><br>
    </td>
  </tr>

  <!-- Version 10 -->
  <tr>
    <td align="center"><i>Version N°10</i></td>
    <td align="center"><img src="https://github.com/user-attachments/assets/03a1e68f-fcf6-40c0-91ea-beff7a2833ab" width="330" height="450"/>
    </td>
    <td>
      <br> <b>Car dimensions:</b> 15 x 18 x 16 cm <br><br> 
We removed the LiDAR housing because, after testing the robot multiple times, we found that vision worked better without it. We also printed the rear wheels, so now all wheels are the same. We modified the gear system, which allowed the robot to complete the 3 laps faster. It now takes less than 10 seconds to complete an entire lap, and it manages to complete the 3 laps in 28 seconds. The small and big gears were interchanged so that the big gear is directly attached to the motor shaft
<br><br>
  <a href="v-photos/vehicle-versions/README.md#version-10">➡️ See more photos 🚗</a><br><br>
    </td>
  </tr>

  <!-- Version 11 -->
  <tr>
    <td align="center"><i>Version N°11</i></td>
    <td align="center"><img src="https://github.com/user-attachments/assets/deba8088-32d4-4846-b635-17d4c11e2836" width="330" height="450"/>
    </td>
    <td>
We noticed that the room lights were affecting our color detection, so we added a 16-LED WS2812 RGB ring light (5V) to keep the lighting consistent. We also moved the LiDAR again. We printed a new housing and placed it at the front, right under the chassis, an adjustment that significantly improved wall detection.
Finally, we replaced the old L298N motor driver with a TB6612FNG. This made a big difference because we can now control the speed more smoothly, starting at around 35%, and we have much better control when reversing and stopping.
<br><br>
  <a href="v-photos/vehicle-versions/README.md#version-11">➡️ See more photos 🚗</a><br><br>
    </td>
  </tr>

  <!-- Version 12 -->
  <tr>
    <td align="center"><i>Version N°12</i></td>
    <td align="center"><img src="v-photos/version-12/views/left.jpg" width="330" height="272"/>
    </td>
    <td>
We redesigned <b>every printed part</b>. One control board now does the work of the old motor driver, one battery powers everything, and we have a new Pi camera and a motor with an encoder. The next sections tell how each change happened.
<br><br>
  <a href="v-photos/vehicle-versions/README.md#version-12">➡️ See more photos 🚗</a><br><br>
    </td>
  </tr>

</table>


<br>

> [!NOTE]
> 🌱 Visit our [`vehicle-versions`](v-photos/vehicle-versions/README.md) folder to see photos and videos of our car evolution.

<br>

<p align="right"><a href="#contents">⬆️ Back to contents</a></p>

---

<p align="center"><img src="https://img.shields.io/badge/06-SYSTEM_SETUP-6d28d9?style=for-the-badge&labelColor=2e1065" height="46" alt="Section 6: System Setup"></p>

<a id="software"></a>

## 6. System Setup

<a id="environment"></a>

### Operating environment overview

A self-driving car needs its parts and programs to work as **one system**. Ours is built in layers, and each one talks to the next:

```mermaid
flowchart LR
  E["<b>Hardware</b><br/>sensors, board,<br/>motor, servo"] <--> D["<b>Raspberry Pi 5</b><br/>the computer"] <--> C["<b>Ubuntu 24.04</b><br/>operating<br/>system"] <--> B["<b>ROS 2 Jazzy</b><br/>carries the<br/>messages"] <--> A["<b>Our code</b><br/>decides"]
```

For example, the LiDAR measures a wall. ROS 2 brings that measurement to our code, our code decides *"turn a little to the left"*, and ROS 2 takes that order to the control board, which moves the front wheels.

<a id="ros"></a>

### **<ins>Robot Operating System (ROS)</ins>** <img width="50" alt="ROS" src="https://github.com/user-attachments/assets/53574d65-315e-4dfd-a8d9-ffb38e892bab" />
ROS is a framework that connects a robot’s software and hardware, making sensors, motors, and programs work together so the robot can perform tasks smoothly. For this project, we use ROS 2 Jazzy, one of the latest versions of ROS 2. You can find the documentation here:  [ROS 2 Documentation: Jazzy](https://docs.ros.org/en/jazzy/index.html)<br>

Without ROS, everything would have to be written in one long, complicated program that’s hard to manage. We can now divide the system into smaller parts, or nodes, that each do one job, making the system easier to build, fix, and expand.<br>

<p align="center">
  <img src="https://github.com/user-attachments/assets/b94b35c9-c47d-48f0-9a54-57789c4cc455" alt="Nodes" width="80%">
</p>

> This is an official animation to better understand how nodes work. Each node does one clear job, like moving wheels or reading sensors, and they talk to each other using topics, services, actions, or parameters.
>  In practice, this is the process:
> 1. Sensors send data to ROS 2 by publishing it on topics.
> 2. Other nodes listen to that data, process it, and decide what the car should do.
> 3. Finally, a controller node sends commands, making the car move accordingly.

<br>

*<ins>Why we use ROS?</ins>*<br>

<table>
  <tr>
    <td><b>Sensor & Actuator Integration</b></td>
    <td>
      ROS connects all sensors and actuators in one system, ensuring seamless coordination. 
      This gives our autonomous car continuous information about its surroundings 
      and optimizes overall performance.
    </td>
  </tr>
  <tr>
    <td><b>Environmental Perception with LiDAR</b></td>
    <td>
      Most manufacturers of advanced sensors, such as LiDARs, provide an official package to use their hardware with ROS. In the case of the DTOF STL-19P, the manufacturer provides a package that automatically publishes the LiDAR data so it can be processed afterward.
    </td>
  </tr>
  <tr>
    <td><b>Support with Python</b></td>
    <td>
      ROS is fully compatible with Python, which allows for versatile and high-level code development. In addition, being open-source, it has a large community that provides support and assistance for robot development.
    </td>
  </tr>
  <tr>
    <td><b>Debugging & Simulation</b></td>
    <td>
      ROS includes tools to quickly debug the content published on topics. It also provides tools such as RViz, which allows real-time data visualization, and Gazebo, which enables running simulations.
    </td>
  </tr>
  <tr>
    <td><b>Efficient Simulation & Debugging</b></td>
    <td>
      Virtual environments like 
      <a href="https://gazebosim.org/home">Gazebo</a> let us fine-tune parameters before implementation. 
      Tools like 
      <a href="https://docs.ros.org/en/humble/Tutorials/Intermediate/RViz/RViz-User-Guide/RViz-User-Guide.html">RViz</a> 
      allow real-time visualization of sensor data and car status, making debugging much easier.
    </td>
  </tr>
</table>



<br>

<a id="ubuntu"></a>

### **<ins>Ubuntu</ins>** <img width="60" alt="UBUNTU" src="https://github.com/user-attachments/assets/38f176af-2d07-41f9-bb14-3ef8eb2c0022" />
Ubuntu is a popular, free, open-source operating system based on Linux. It is known for being reliable, flexible, and widely used in both research and industry. In our project, we use Ubuntu 24.04 as the **foundation that runs on the Raspberry Pi**.<br>

Ubuntu manages the Raspberry Pi’s resources efficiently, ensuring it runs correctly. It provides drivers and compatibility for sensors and external hardware, making integration easier. Ubuntu also allows us to install and run ROS 2 Jazzy and gives us access to important libraries and tools that simplify tasks such as sensor communication and system development.<br>

We use Ubuntu because of its stability and compatibility with ROS 2 Jazzy. Since ROS 2 packages are officially distributed for Ubuntu, using this operating system guarantees that we can easily install and manage the software needed for our car.
<br><br>

<a id="raspberry"></a>

### **<ins>Raspberry Pi</ins>** <img width="80" alt="Raspberry" src="https://github.com/user-attachments/assets/6e218c1a-8fe1-47a2-8ae5-1719956508fa" />
The Raspberry Pi is a small computer that works as the brain of our car. It is powerful enough to run Ubuntu, ROS 2, and our algorithms in real time. In our project, we use the Raspberry Pi 5, which you can find here: [Raspberry Pi 5](https://www.raspberrypi.com/products/raspberry-pi-5/)<br>


<a id="run"></a>

### ▶️ How to run our code

This is the code that drives Sami. To run it, follow these steps in order.

**Step 1 · Prepare the memory card.** With [Raspberry Pi Imager](https://www.raspberrypi.com/software/), write **Ubuntu 24.04** to the card and set the Wi-Fi, SSH (to work on the Pi from a laptop) and its name.

<table width="100%">
  <tr>
    <td width="25%" align="center"><img src="https://github.com/user-attachments/assets/f6ee9449-517c-443a-aad2-c7a4913f8334" alt="Imager step 1"></td>
    <td width="25%" align="center"><img src="https://github.com/user-attachments/assets/0990b9f5-a0a7-408b-a90b-2e9086ae6032" alt="Imager step 2"></td>
    <td width="25%" align="center"><img src="https://github.com/user-attachments/assets/8b716aad-e25b-4ff4-a92a-8e5e1b085319" alt="Imager step 3"></td>
    <td width="25%" align="center"><img src="https://github.com/user-attachments/assets/c0f70529-b1b9-4ce7-b0c2-3803a02c44db" alt="Imager step 4"></td>
  </tr>
</table>

**Step 2 · Build the car** and connect it as in the [assembly instructions](#assembly) and the [wiring](#wiring).

**Step 3 · Get the code and install everything.**

```bash
git clone https://github.com/strvaeq/Robotek-WRO2026.git
cd Robotek-WRO2026
bash tools/setup-pi.sh
```

**Step 4 · Set up the camera.** The Pi camera needs `rpicam-vid`, from [Raspberry Pi's camera software](https://www.raspberrypi.com/documentation/computers/camera_software.html) (`rpicam-apps`). Our setup command does not install it, so install it yourself. Then check that everything is ready:

```bash
bash tools/setup-pi.sh --check
```

**Step 5 · Run a challenge.** First the Open, or the Obstacle:

```bash
bash tools/car-run.sh open
```

```bash
bash tools/obstacle-round.sh
```

When the lights of the board **blink green**, press the button to start. More options are in the [software guide](src/README.md).

> [!WARNING]
> **Risk:** Wi-Fi left on during a round is not allowed.<br>
> **What we do:** Turning it off is on our checklist before each round.

> [!CAUTION]
> The first time, put the car **on blocks, with the wheels in the air**.

> [!TIP]
> If you build the car differently (another gear, servo or sensor position), [calibrate it](#calibration) before running.

<p align="right"><a href="#contents">⬆️ Back to contents</a></p>

---

<p align="center"><img src="https://img.shields.io/badge/07-MOBILITY_MANAGEMENT-6d28d9?style=for-the-badge&labelColor=2e1065" height="46" alt="Section 7: Mobility Management"></p>

<a id="mobility"></a>

## 7. Mobility Management

This section is about how Sami moves. For each system we start **from the beginning**, so you can see how we got to what we use today.

<a id="chassis"></a>

### 7.1 Chassis: the body of the car

The chassis holds everything, so its shape decides where each part can go. We began with cardboard and acrylic, and then used a kit as a base (you can see them in [our story](#evolution)). The biggest lesson came when we made our own.

Our first own base was a **thin, flat board of MDF wood**. It gave us a smaller car with our own holes, but nothing supported it from below, and it **broke** at the narrow front, where the LiDAR hangs. We held it with a splint for a while.

<p align="center"><img src="v-photos/version-12/early-wooden-plate-b.jpg" width="420" alt="Flat MDF base broken at the front and held with a splint"></p>

We did not just glue it back. We changed the **material** to 3D-printed plastic and **redesigned** the base, with a raised edge and **crossed ribs** underneath so it does not bend. This is the base Sami uses today.

<table width="100%">
  <tr>
    <td align="center" width="50%"><img src="v-photos/version-12/base-top-view.jpg" height="300" alt="The printed base from above"></td>
    <td align="center" width="50%"><img src="v-photos/version-12/base-ribs.jpg" height="300" alt="The crossed ribs underneath"></td>
  </tr>
  <tr>
    <td align="center"><sub>The printed base from above</sub></td>
    <td align="center"><sub>The crossed ribs underneath</sub></td>
  </tr>
</table>

> [!NOTE]
> ⚖️ **Why a printed base instead of a flat wooden board?**<br>
> The flat board broke where the LiDAR hangs. Printing lets us add ribs and an edge only where the base needs strength, and make each hole where our parts go.

Today the car has four wheels: the back ones drive and the front ones steer.

<p align="center"><img src="other/media/sami-size.png" width="85%" alt="Size of Sami over a photo from above: about 233 by 148 millimetres"></p>

---

<a id="steering"></a>

### 7.2 Steering System (Ackermann)

In a car, the inner wheel has to turn a little more than the outer one, so that both follow circles with the same centre and the tyres do not drag. This is called **Ackermann steering**. We first tried the idea in cardboard.

<p align="center"><img src="https://github.com/user-attachments/assets/e0737324-a5cf-4572-a5b5-0b8b80164b68" width="380" alt="Cardboard steering seen from above"></p>

#### ⚒️ Our own changes

First we **printed our own steering**: a **stepper motor** with a gear moved a toothed bar (a rack). The small teeth came out uneven and, when we made them bigger, the system took too much space.

<p align="center"><img src="https://github.com/user-attachments/assets/f22c57f3-750a-4c45-b74f-25ad38bc6ada" width="260" alt="Our first printed steering on the 3D printer"></p>

So we changed to the linkage of the **Hiwonder kit**, moved by a **servo**. It uses rods and screws instead of teeth, and it was smaller and smoother.

<p align="center"><img src="https://github.com/user-attachments/assets/4843c1d0-fb98-4bd4-b9e3-5fe4925295cd" width="380" alt="Steering linkage of the kit with its servo"></p>

> [!WARNING]
> With the servo **lying flat**, the car turned less to one side than to the other, and corners got harder. We had to move it.

We stood the servo **upright**, facing down under the chassis. The rods got more room to move, both sides turned better and the car could be shorter.

<table width="100%">
  <tr>
    <td align="center" width="33%"><img src="https://github.com/user-attachments/assets/c2211141-81ed-4bbd-ad60-2111033b03cd" width="100%" alt="Before: servo lying flat"></td>
    <td align="center" width="33%"><img src="https://github.com/user-attachments/assets/fe8e9d70-c1c7-496e-81b4-c050766807a8" width="100%" alt="The idea, tested on cardboard"></td>
    <td align="center" width="33%"><img src="https://github.com/user-attachments/assets/85a6c25b-8473-4ee0-b0c3-f3ce70bd4888" width="100%" alt="After: servo upright"></td>
  </tr>
  <tr>
    <td align="center"><sub>Before: servo lying flat</sub></td>
    <td align="center"><sub>The idea, tested on cardboard</sub></td>
    <td align="center"><sub>After: servo upright</sub></td>
  </tr>
</table>

#### 🪢 It got stuck, and a wire showed the way

With our new base we found another problem: the servo moved the wheels with **one rod only**, and when it went past its limit it **jammed**. Before making a new part, we tied a **wire** from the servo arm to the other side of the steering. It showed that a second link could solve it, so the wire became **one more rod**. Today the servo is linked to both sides.

<table width="100%">
  <tr>
    <td align="center" width="33%"><img src="v-photos/version-12/steering-jammed.jpg" height="250" alt="The problem: it jammed"></td>
    <td align="center" width="33%"><img src="v-photos/version-12/bottom-view-steering-linkage.jpg" height="250" alt="The test: a wire"></td>
    <td align="center" width="33%"><img src="v-photos/version-12/underside-today.jpg" height="250" alt="Today: one more rod"></td>
  </tr>
  <tr>
    <td align="center"><sub>The problem: it jammed</sub></td>
    <td align="center"><sub>The test: a wire</sub></td>
    <td align="center"><sub>Today: one more rod</sub></td>
  </tr>
</table>

<p align="center"><img src="other/media/steering-linkage.gif" width="240" alt="The wire prototype moving"></p>

> [!NOTE]
> ⚖️ **Why a servo with a linkage instead of a stepper motor with a printed rack?**<br>
> The printed teeth were uneven and the rack took too much space. The linkage is compact, and the servo goes straight to the angle we ask for.

#### 📐 How much can it turn?

We drove circles and measured them to learn the real angle of the wheels for each servo position. The software limits it to 19° on each side. In the Obstacle we use at most 17.5°, so the smallest circle Sami can draw has a radius of about **37 cm**:

```math
R = \frac{\text{distance between axles}}{\tan(\text{wheel angle})} = \frac{117.4}{\tan 17.5^\circ} \approx 372\ \text{mm}
```

That number matters: it is the reason the car has to **plan its path ahead** in the Obstacle Challenge.

> [!WARNING]
> **Risk:** the servo does not obey, and the car asks for a full turn but barely turns. This happened to us.<br>
> **What we do:** The program notices it and stops for a moment to centre the wheels, and we check the servo mounting before each round. A better mounting reduced the problem.

---

<a id="drive"></a>

### 7.3 Motor and Drivetrain

Sami has **one motor** that moves the back axle through two gears. Our first car also had one. With the kit we used two motors joined by gears, so that they worked as one drive, and when we made our own chassis we went back to a single motor because it saved space.

<p align="center"><img src="v-photos/version-12/bottom-view.jpg" width="300" alt="One motor on the base seen from below"></p>

A gap near the axle supports made the axle wobble, so we printed small round **spacers** to hold it firmly.

<p align="center"><img src="https://github.com/user-attachments/assets/6c35f5b0-4c04-4e40-a79d-c3ad8ee8d3b9" width="360" alt="Printed spacers on the axle, circled"></p>

#### ⚙️ The gears

In version 10 we put a **big gear on the motor**:

* the motor turned a gear of **54 teeth**;
* it moved a smaller one of **30 teeth** on the rear axle;
* so the wheels turned **faster**, but with **less force**.

<table width="100%">
  <tr>
    <td align="center" width="50%"><img src="v-photos/vehicle-versions/gears-ratio.png" height="240" alt="A big gear driving a small one: more speed"></td>
    <td align="center" width="50%"><img src="v-photos/version-12/gears-before.jpg" height="240" alt="Those gears on our car"></td>
  </tr>
  <tr>
    <td align="center"><sub>A big gear driving a small one: more speed</sub></td>
    <td align="center"><sub>Those gears on our car</sub></td>
  </tr>
</table>

In later tests the motor stalled, and **one motor burned**. 🔥

#### 🔁 A new motor and equal gears

We chose a motor **with an encoder**, so the control board can hold the speed we ask for. Its shaft did not fit our gears: first we made it thicker with a printed piece (purple), and finally we **swapped the shafts** of the two motors.

<table width="100%">
  <tr>
    <td align="center" width="50%"><img src="v-photos/version-12/motor-thick-shaft.jpg" height="260" alt="First try: a printed piece on the shaft"></td>
    <td align="center" width="50%"><img src="v-photos/version-12/motor-shaft-comparison-b.jpg" height="260" alt="The two motors side by side"></td>
  </tr>
  <tr>
    <td align="center"><sub>First try: a printed piece on the shaft</sub></td>
    <td align="center"><sub>The two motors side by side</sub></td>
  </tr>
</table>

Today both printed gears are **the same size (1:1)**. We lose some speed and gain the force the car needs.

<table width="100%">
  <tr>
    <td align="center" width="50%"><img src="v-photos/version-12/gears-today.jpg" height="260" alt="Equal gears on Sami"></td>
    <td align="center" width="50%"><img src="v-photos/version-12/printed-gears.jpg" height="260" alt="The gears we printed"></td>
  </tr>
  <tr>
    <td align="center"><sub>Equal gears on Sami</sub></td>
    <td align="center"><sub>The gears we printed</sub></td>
  </tr>
</table>

#### 🧮 Does it have enough force?

We calculate how much turning force (**torque**) the rear axle needs in the hardest case: a car of 1.5 kg (the maximum allowed), speeding up at 1 m/s², with a friction of 0.03 (an estimate we still have to measure). Our wheel radius is 3.05 cm.

```math
\text{force} = 0.03\times1.5\times9.81 + 1.5\times1 = 1.94\ \text{N}
\qquad
\text{torque needed} = 1.94\times0.0305 = 0.059\ \text{N·m}
```

The [motor's maker](https://www.hiwonder.com/products/310-dc-gear-encoder-motor) says it can give up to **0.098 N·m**. This picture compares it with what we need, with each pair of gears:

<p align="center"><img src="other/media/torque.png" width="100%" alt="With the old gears the torque is 0.054 N m, less than the 0.059 needed; with equal gears it is 0.098 N m, 1.7 times what is needed"></p>

> [!NOTE]
> ⚖️ **Why equal gears instead of faster ones?**<br>
> The faster gears left less force than the car needs, and a motor burned. We accept less speed to get 1.7 times the force.

> [!NOTE]
> ⚖️ **Why a motor with an encoder and a board that holds the speed, instead of a simple motor driver?**<br>
> With the old driver the speed changed with the battery.

That margin is not very big, so we keep the car light. The motor also has a **minimum speed**: with these gears it does not move well below about 0.25 m/s. When our Obstacle code asks for something slower (leaving or entering the parking space), the start command raises it to that minimum, and the car moves in short moves.

---

<a id="camera-mount"></a>

### 7.4 Camera Mount

Where the camera looks decides what Sami can see. After the webcam on top of our early cars, we tried several posts:

<table width="100%">
  <tr>
    <td align="center" width="33%"><img src="https://github.com/user-attachments/assets/5613653d-a9dd-4be1-9191-d12d57866fbf" height="200" alt="Version 8: a printed post"></td>
    <td align="center" width="33%"><img src="https://github.com/user-attachments/assets/81dd8b1f-80eb-43c6-a5ef-7c76e58bf5a9" height="200" alt="Version 9: a new post"></td>
    <td align="center" width="33%"><img src="https://github.com/user-attachments/assets/703cb761-a5a8-4947-89fc-95f335f7c44b" height="200" alt="Version 11: with a ring of LEDs"></td>
  </tr>
  <tr>
    <td align="center"><sub>Version 8: a printed post</sub></td>
    <td align="center"><sub>Version 9: a new post</sub></td>
    <td align="center"><sub>Version 11: with a ring of LEDs</sub></td>
  </tr>
</table>

On a new field we need to aim the camera again, so today its head **tilts on a screw** ([today's camera support](#part-camera)).

**✅ Good:** we can adjust and calibrate it on the real field without printing a new part.<br>
**⚠️ Not so good:** it is less stable. If it moves, we have to calibrate it again.

---

<a id="parts"></a>

### 7.5 3D design and printed parts

At first our cars mixed boards, parts of many colours, spacers and tape. When one part moved, others had to change too. In version 12 we **redesigned all the printed parts** so each component has its own place.

<table width="100%">
  <tr>
    <td width="33%" align="center"><img src="v-photos/version-12/cad-base-b.jpg" height="210" alt="Base in the design program"></td>
    <td width="33%" align="center"><img src="v-photos/version-12/slicer-printing.jpg" height="210" alt="Preparing the print"></td>
    <td width="33%" align="center"><img src="other/media/3d-printing-parts.gif" height="210" alt="3D printer working"></td>
  </tr>
  <tr>
    <td align="center"><sub>1 · Design</sub></td>
    <td align="center"><sub>2 · Prepare the print</sub></td>
    <td align="center"><sub>3 · Print</sub></td>
  </tr>
</table>

This part goes from the big picture to the small one: [the whole car](#cad-car) → [its pieces apart](#cad-exploded) → [our printed parts, one by one](#cad-parts).

<a id="cad-car"></a>

#### 🚗 The whole car in 3D

<table width="100%">
  <tr>
    <td width="50%" align="center"><img src="models/version-12/renders/car-front-right.png" width="100%" alt="3D model of Sami from the front, control board side"></td>
    <td width="50%" align="center"><img src="models/version-12/renders/car-front-left.png" width="100%" alt="3D model of Sami from the front, Raspberry Pi side"></td>
  </tr>
  <tr>
    <td align="center"><sub>Control board side</sub></td>
    <td align="center"><sub>Raspberry Pi side</sub></td>
  </tr>
</table>

> [!IMPORTANT]
> The model is **not exactly the real car**. The motor, gears, back axle, rear sensor, button and battery are not in it, we do not draw the steering because the model has only a few of its pieces (see the [real steering](#steering)), and the camera sits where our earlier camera was. We left out of these pictures a small back plate that the model has and the car does not. [More about the model](models/version-12/full-assembly/README.md).

<a id="cad-exploded"></a>

#### 🧩 The pieces apart

<p align="center"><img src="models/version-12/renders/car-exploded.png" width="90%" alt="Exploded view of Sami with numbered pieces"></p>

| No. | Piece | Where it comes from |
| :--: | --- | --- |
| **1** | Camera (Pi Camera 3 Wide) | 🛒 Bought |
| **2** | Camera support | 🟣 We designed and printed it |
| **3** | Button holder | 🟣 We designed and printed it |
| **4** | Raspberry Pi 5 | 🛒 Bought |
| **5** | Electronics box | 🟣 We designed and printed it |
| **6** | Control board (RRC Lite) | 🛒 Bought |
| **7** | Steering servo | 🛒 Bought |
| **8** | Rear sensor holder | 🟣 We designed and printed it |
| **9** | Base plate | 🟣 We designed and printed it |
| **10** | Wheels | 🟣 Printed rims · 🛒 bought silicone tyres |
| **11** | LiDAR | 🛒 Bought |

<a id="cad-parts"></a>

#### 🟣 Our printed parts, one by one

[1 · Base plate](#part-base) · [2 · Electronics box](#part-box) · [3 · Camera support](#part-camera) · [4 · Rear sensor holder](#part-rear) · [5 · Button holder](#part-button) · [6 · Wheel rim](#part-wheel)

> [!TIP]
> Click an **STL** file: GitHub shows it in 3D and you can turn it around. All the files are in [`models`](models/README.md).

<a id="part-base"></a>

<p align="center"><img src="models/version-12/cards/base.png" width="100%" alt="Base plate: 3D design, measures and photo on Sami"></p>

It is the <b>chassis</b>. The front end is <b>lower</b>, so the LiDAR stays under the top of the walls. It has a hole where the servo stands upright, and crossed ribs underneath so it does not bend.<br>
<sub><b>Size:</b> 232 × 90 × 36 mm &nbsp;·&nbsp; <b>Quantity:</b> 1 &nbsp;·&nbsp; <b>Files:</b> <a href="models/version-12/base_plate.stl">STL</a></sub>

<a id="part-box"></a>

<p align="center"><img src="models/version-12/cards/electronics-housing.png" width="100%" alt="Electronics box: 3D design, measures and photo on Sami"></p>

It sits over the servo. The <b>Raspberry Pi</b> goes on one side and the <b>control board</b> on the other, so the cables stay short.<br>
<sub><b>Size:</b> 90 × 90 × 64 mm &nbsp;·&nbsp; <b>Quantity:</b> 1 &nbsp;·&nbsp; <b>Files:</b> <a href="models/version-12/case.stl">STL</a></sub>

<a id="part-camera"></a>

<p align="center"><img src="models/version-12/cards/camera-support.png" width="100%" alt="Camera support: 3D design, measures and photo on Sami"></p>

It holds the camera <b>behind and above the LiDAR</b>, looking down, without blocking it. Its head tilts on a screw.<br>
<sub><b>Size:</b> 39 × 47 × 62 mm &nbsp;·&nbsp; <b>Quantity:</b> 1 &nbsp;·&nbsp; <b>Files:</b> <a href="models/version-12/camera_support.stl">STL</a></sub>

<a id="part-rear"></a>

<p align="center"><img src="models/version-12/cards/rear-sensor-bracket.png" width="100%" alt="Rear sensor holder: 3D design, measures and photo on Sami"></p>

It keeps the small distance sensor looking <b>backwards</b>. 🤫 Fun fact: the sensor is glued to it with silicone.<br>
<sub><b>Size:</b> 30 × 23 × 26 mm &nbsp;·&nbsp; <b>Quantity:</b> 1 &nbsp;·&nbsp; <b>Files:</b> <a href="models/version-12/rear_sensor_bracket.stl">STL</a> · <a href="models/version-12/rear_sensor_bracket.step">STEP</a></sub>

<a id="part-button"></a>

<p align="center"><img src="models/version-12/cards/button-holder.png" width="100%" alt="Button holder: 3D design, measures and photo on Sami"></p>

It is designed to keep the Start button on <b>top</b>, easy to press without moving the car.<br>
<sub><b>Size:</b> 18 × 18 × 2.5 mm &nbsp;·&nbsp; <b>Quantity:</b> 1 &nbsp;·&nbsp; <b>Files:</b> <a href="models/version-12/button_holder.stl">STL</a> · <a href="models/version-12/button_holder.step">STEP</a></sub>

<a id="part-wheel"></a>

<p align="center"><img src="models/version-12/cards/wheel-rim.png" width="100%" alt="Wheel rim: 3D design, measures and photo on Sami"></p>

We print the rim and put a silicone suitcase-wheel protector around it as a <b>tyre</b> (61 mm).<br>
<sub><b>Size:</b> Ø 60 × 12 mm &nbsp;·&nbsp; <b>Quantity:</b> 4 &nbsp;·&nbsp; <b>Files:</b> <a href="models/version-12/wheel_rim.stl">STL</a></sub>

The sizes in the drawings are the outer measures of each STL file. The files of our gears and of the piece we use to place the car in the parking space are still missing.

<p align="right"><a href="#contents">⬆️ Back to contents</a></p>

---

<p align="center"><img src="https://img.shields.io/badge/08-POWER_AND_SENSE_MANAGEMENT-6d28d9?style=for-the-badge&labelColor=2e1065" height="46" alt="Section 8: Power And Sense Management"></p>

<a id="power"></a>

## 8. Power and Sense Management

<a id="power-source"></a>

### 8.1 How the power changed

Our first car used a **power bank** for the computer and **lithium batteries** for the rest. We changed batteries several times as the car asked for more current, and at one point the motor had **its own battery**. Today **one 7.4 V battery** feeds the control board, and the board shares the energy:

<p align="center"><img src="schemes/power-distribution.svg" width="80%" alt="How power is shared"></p>

The board gives 5 V to the Raspberry Pi, which powers the sensors, and it also moves the motor and the servo. With one battery there is less to charge and wire. The danger is that the motor lowers the voltage and restarts the computer, so we measured it: in ten tests, the Pi's input never went below **4.80 V** (the Pi warns at about 4.63 V). Those tests used our previous motor driver.

**How much energy does it need?** These are estimates with high values:

| What uses it | Normal | At most |
| --- | :--: | :--: |
| Computer and sensors | 1.5 A | 2.0 A |
| Motor | 0.65 A | 1.4 A |
| Steering servo | 0.3 A | 3.0 A |
| **Total from the battery** | **about 2.5 A** | **about 6.4 A** |

With a 1.5 Ah battery used to 80 %, the car can work for about **29 minutes**. The [full calculation](other/docs/power-and-calibration.md#budget) is on its own page.

> [!CAUTION]
> The car has **no fuse** yet, and the board's switch only turns off the motor: to switch everything off, unplug the battery. Charge it only with a charger for this type of battery and never leave it alone.

---

> [!NOTE]
> ⚖️ **Why one battery instead of two?**<br>
> In our ten tests the voltage of the computer stayed safe with one battery, and the car is simpler to charge and wire.

> [!WARNING]
> **Risk:** the battery gets low in the middle of a day.<br>
> **What we do:** The program warns us, and we keep a charged battery ready.

<a id="sensors"></a>

### 8.2 How Sami learned to see

**Distance.** We started with **infrared sensors**, which only look in one direction. With the **LiDAR** we could see all around, but its place mattered a lot: on top, it looked over the walls; later we lowered the car, tried it with a small tilt and finally put it **at the front, low and level**. Its laser travels 30 mm above the floor, under the 100 mm walls. The car's own body hides part of its view, so we use 110° to each side.

**Colour.** We went from a **webcam** to a small **USB camera**, which saw about 66° and sometimes missed signs after a corner. Today we use the **Pi Camera 3 Wide**, set to see about **102°**.

**Behind and direction.** The LiDAR cannot see behind, so we added a small **distance sensor at the back**. A **gyroscope** inside the control board tells how fast the car is turning, which helps it keep its direction in corners.

> [!NOTE]
> ⚖️ **Why the Pi Camera 3 Wide instead of a USB camera?**<br>
> It sees much wider: our USB camera saw about 66° and sometimes missed signs after a corner.

> [!NOTE]
> ⚖️ **Why a better camera instead of a ring of lights?**<br>
> We first added a ring of 16 LEDs so the camera could see colours better. In the end we chose a better camera instead, and Sami no longer has the ring.

<a id="sensor-lidar"></a>

#### 📡 LiDAR LD19: our main sensor

<p align="center"><img src="other/media/sensors/lidar-ld19-dimensions.png" width="85%" alt="LiDAR LD19 with its measures in millimetres, from the side and from above"></p>
<p align="center"><sub>Measures of the sensor in millimetres (maker's drawing).</sub></p>

<table width="100%">
  <tr>
    <td width="55%">A spinning laser measures the distance to everything around it, in one flat slice. It is how Sami finds the <b>walls</b>, the <b>signs</b> and the <b>parking space</b>, and how it estimates where it is.<br><br><b>Where it goes:</b> at the <b>front</b>, on the lower end of the base, <b>level</b>. Its laser is 30 mm above the floor, so it hits the 100 mm walls and signs. On top of the car it looked over the walls.<br><br><b>What we use:</b> 110° to each side, because Sami's own body hides the back.<br><br><b>Size:</b> 38.59 × 38.59 × 34.80 mm (the body), 54 mm across its mounting ears.</td>
    <td width="45%" align="center"><img src="v-photos/version-12/lidar-on-printed-tab.jpg" height="320" alt="LiDAR mounted on the front tab of the printed base"><br><sub>On the front tab of our base, while we built it</sub></td>
  </tr>
</table>

<a id="sensor-camera"></a>

#### 📷 Pi Camera 3 Wide

The LiDAR cannot see colour, so the camera tells Sami if a sign is **red** or **green** and which **floor line** it sees. It is the Raspberry Pi Camera Module 3 Wide (Sony IMX708 sensor).

**Where it goes:** behind and above the LiDAR, on its [printed support](#part-camera), **142 mm high** and tilted **8° down**, so the LiDAR does not block its view. We use about **102°** from side to side. Its head tilts on a screw, so we aim it again on a new field.

#### 📏 Rear sensor and 🧭 gyroscope

The small **VL53L0X** goes at the **back**, in its [printed holder](#part-rear): it measures what the LiDAR cannot see when Sami reverses. The **gyroscope** is inside the control board and tells how fast the car is turning.

<a id="placement"></a>

#### 📍 Where each one goes, and what it sees

<p align="center"><img src="other/media/strategy/sensor-placement.png" width="100%" alt="Side and top drawings of what the LiDAR and the camera see"></p>

**Why the camera is placed like this.** It is 142 mm high, tilted 8° down, and sees about 69.6° from top to bottom. So the closest floor it can see is about 15 cm ahead, and any sign farther than that fits in the picture:

```math
d = \frac{142}{\tan(8^\circ + 69.6^\circ/2)} \approx 153\ \text{mm}
```

---

> [!WARNING]
> **Risk:** different light changes how the camera sees red and green.<br>
> **What we do:** We adjust the colours at the competition place.

<a id="bom"></a>

### 8.3 Bill of materials (BOM) 🧾

Prices are in US dollars, before shipping and taxes. They are the ones we collected when we made the list, so they can change. Where it says *not recorded*, we do not have the price or the shop yet.

<table>
  <tr>
    <th width="19%">Part</th>
    <th width="48%">Why we chose it</th>
    <th width="6%">Qty</th>
    <th width="13%">Price each (US$)</th>
    <th width="14%">Where to buy</th>
  </tr>
  <tr><td colspan="5"><b>🧠 Brain and power</b></td></tr>
  <tr>
    <td align="center"><img src="v-photos/version-12/parts/raspberry-pi-5.png" width="130" alt="Raspberry Pi 5 (8 GB)"><br><b>Raspberry Pi 5 (8 GB)</b></td>
    <td>It runs Ubuntu, ROS 2, the camera and our code at the same time. Our first cars used a Raspberry Pi 4.</td>
    <td align="center">1</td>
    <td align="center">200.00</td>
    <td align="center"><a href="https://www.amazon.com/dp/B0CK2FCG1K">Amazon</a></td>
  </tr>
  <tr>
    <td align="center"><img src="v-photos/version-12/parts/rrc-lite.png" width="130" alt="Hiwonder RRC Lite"><br><b>Hiwonder RRC Lite</b></td>
    <td>One board powers the Pi, drives the motor and the servo and includes a gyroscope. It replaced our motor driver and a second battery.</td>
    <td align="center">1</td>
    <td align="center">40.00</td>
    <td align="center"><a href="https://www.hiwonder.com/products/rrc-lite">Hiwonder</a></td>
  </tr>
  <tr>
    <td align="center"><img src="v-photos/version-12/parts/battery.png" width="130" alt="Battery 7.4 V (2 × 18650)"><br><b>Battery 7.4 V (2 × 18650)</b></td>
    <td>One battery feeds the whole car. We have four, so one is always charged. <sub>Capacity still to be checked on the label.</sub></td>
    <td align="center">4</td>
    <td align="center">8.50</td>
    <td align="center"><a href="https://es.aliexpress.com/item/1005006551849511.html">AliExpress</a></td>
  </tr>
  <tr><td colspan="5"><b>👀 Sensors</b></td></tr>
  <tr>
    <td align="center"><img src="v-photos/version-12/parts/lidar.png" width="130" alt="LiDAR LD19 + USB adapter"><br><b>LiDAR LD19 + USB adapter</b></td>
    <td>It measures distance all around, so one sensor finds walls, signs and the parking space. It has an official ROS 2 driver.</td>
    <td align="center">1</td>
    <td align="center">100.00</td>
    <td align="center"><a href="https://www.hiwonder.com/products/stl-19p-d500-lidar">Hiwonder</a></td>
  </tr>
  <tr>
    <td align="center"><img src="v-photos/version-12/parts/camera.png" width="130" alt="Pi Camera 3 Wide"><br><b>Pi Camera 3 Wide</b></td>
    <td>The LiDAR cannot see colour. Its wide lens keeps a sign in view while turning; our USB camera saw much less and missed signs.</td>
    <td align="center">1</td>
    <td align="center">35.00</td>
    <td align="center"><a href="https://www.seeedstudio.com/Raspberry-Pi-Camera-3-Wide-p-5576.html">Seeed Studio</a></td>
  </tr>
  <tr>
    <td align="center"><img src="v-photos/version-12/parts/vl53l0x.png" width="130" alt="Distance sensor VL53L0X"><br><b>Distance sensor VL53L0X</b></td>
    <td>The LiDAR cannot see behind the car. This small, cheap sensor stops it when reversing to park.</td>
    <td align="center">1</td>
    <td align="center">1.86</td>
    <td align="center"><a href="https://es.aliexpress.com/item/1005012456139246.htm">AliExpress</a></td>
  </tr>
  <tr><td colspan="5"><b>⚙️ Movement</b></td></tr>
  <tr>
    <td align="center"><img src="v-photos/version-12/parts/motor.png" width="130" alt="Motor JGA27-310R with encoder"><br><b>Motor JGA27-310R with encoder</b></td>
    <td>Small, and its encoder lets the board hold the speed we ask for.</td>
    <td align="center">1</td>
    <td align="center">10.00</td>
    <td align="center"><a href="https://www.hiwonder.com/products/310-dc-gear-encoder-motor">Hiwonder</a></td>
  </tr>
  <tr>
    <td align="center"><img src="v-photos/version-12/parts/servo.png" width="130" alt="Servo LD-1501 (15 kg·cm)"><br><b>Servo LD-1501 (15 kg·cm)</b></td>
    <td>It moves the steering precisely. It replaced the stepper motor and toothed bar that did not work well.</td>
    <td align="center">1</td>
    <td align="center">6.63</td>
    <td align="center"><a href="https://es.aliexpress.com/item/1005002990973782.html">AliExpress</a></td>
  </tr>
  <tr>
    <td align="center"><img src="v-photos/version-12/parts/tyres.png" width="130" alt="Suitcase wheel protectors"><br><b>Suitcase wheel protectors</b></td>
    <td>Silicone rings, 61 mm, that give our printed wheels grip.</td>
    <td align="center">4</td>
    <td align="center">not recorded</td>
    <td align="center">not recorded</td>
  </tr>
  <tr>
    <td align="center"><img src="models/version-12/steering-kit/knuckle-left.png" width="130" alt="Steering kit pieces"><br><b>Steering kit pieces</b></td>
    <td>Linkage, wheel hubs and bearings from a Hiwonder kit: they gave us a compact, smooth steering.</td>
    <td align="center">1 set</td>
    <td align="center">not recorded</td>
    <td align="center">not recorded</td>
  </tr>
  <tr><td colspan="5"><b>🔘 Button, cables and screws</b></td></tr>
  <tr>
    <td align="center"><img src="v-photos/version-12/parts/button.png" width="130" alt="Push button"><br><b>Push button</b></td>
    <td>The rules ask for one button to start.</td>
    <td align="center">1</td>
    <td align="center">0.06</td>
    <td align="center"><a href="https://www.amazon.com/dp/B07VSNN9S2/">Amazon</a></td>
  </tr>
  <tr>
    <td align="center"><img src="v-photos/version-12/parts/dupont-wires.png" width="130" alt="Dupont wires (pack of 120)"><br><b>Dupont wires (pack of 120)</b></td>
    <td>To connect the rear sensor and the button without soldering to the Pi.</td>
    <td align="center">2</td>
    <td align="center">7.00</td>
    <td align="center"><a href="https://www.amazon.com/dp/B01EV70C78">Amazon</a></td>
  </tr>
  <tr>
    <td align="center"><img src="v-photos/version-12/parts/usb-cable.png" width="130" alt="USB cables and camera ribbon"><br><b>USB cables and camera ribbon</b></td>
    <td>Two USB cables (LiDAR and board), one USB-C for power and the ribbon for the camera.</td>
    <td align="center">4</td>
    <td align="center">not recorded</td>
    <td align="center">not recorded</td>
  </tr>
  <tr>
    <td align="center"><img src="v-photos/version-12/parts/screws.png" width="130" alt="Screws and nuts"><br><b>Screws and nuts</b></td>
    <td>M2×10 (7), M2×14 (1) and M2 nuts (8) for the Pi and board; PA2×6 (4) for the LiDAR; M1.6×16 with nuts (2) for the camera.</td>
    <td align="center">1 set</td>
    <td align="center">not recorded</td>
    <td align="center">not recorded</td>
  </tr>
  <tr>
    <td align="center"><img src="v-photos/version-12/parts/filament.png" width="130" alt="3D printing filament"><br><b>3D printing filament (purple)</b></td>
    <td>For our base, box, supports, gears and wheel rims.</td>
    <td align="center">—</td>
    <td align="center">not recorded</td>
    <td align="center">not recorded</td>
  </tr>
  <tr><td colspan="3" align="right"><b>Total of the parts with a price (with four batteries)</b></td>
    <td align="center"><b>441.55</b></td><td></td></tr>
</table>

<sub>Pictures of the parts are for reference: the button, screw and filament are our own drawings, and the camera photo shows the maker's board. Sources in the [credits](#credits).</sub>

---

<a id="small"></a>
<a id="wiring"></a>

### 8.4 Wiring diagram

<p align="center"><img src="schemes/wiring-diagram-visual.png" width="95%" alt="Wiring diagram of Sami"></p>

| Connect | To |
| --- | --- |
| 🔋 Battery | The power input of the control board |
| 🎛️ Control board, USB-C power | The power input of the Raspberry Pi |
| 🎛️ Control board, USB data | A USB port of the Raspberry Pi |
| ⚙️ Motor | Port **M2** of the board |
| 🛞 Servo | Port **J4** of the board |
| 📡 LiDAR (with its adapter) | A USB port of the Raspberry Pi |
| 📷 Camera | The camera port (CSI) of the Raspberry Pi |
| 📏 Rear sensor | Pins 1 (power), 3 (SDA) and 5 (SCL), and a ground pin |
| 🔘 Button | Pin 36 (GPIO 16) and a ground pin |

Any ground pin of the Raspberry Pi works; the drawing uses pin 9 for the sensor and pin 34 for the button. More detail: [pin by pin](other/docs/power-and-calibration.md#pins).

---

<a id="calibration"></a>

### 8.5 Calibration

| What | How we do it |
| --- | --- |
| 🧭 Gyroscope | When we press Start, the car stays still for a moment and measures the gyroscope's small error. The rules do not allow doing it before |
| 🛞 Steering | We drive circles, measure them and save the real wheel angles ([the tool](tools/steer_calibration.py)) |
| 🏎️ Speed | We drive along a wall and measure with the LiDAR |
| 📷 Camera | If we move it, we measure its angles again |
| 🎨 Colours | We adjust red and green on the field, with the lights of that place |
| 📏 Rear sensor | We compared it with a ruler and the code corrects its readings |

---

<a id="failures"></a>

### 8.6 What failed and what we did

| What happened | What we did |
| --- | --- |
| Electrical noise disconnected the USB of the board | Its program now reconnects by itself |
| Camera pictures arrived late and the car kept stopping | We accept slightly older pictures |
| The camera stopped working during a round | The car continues with the colours it remembers |
| The motor overheated pushing against a wall | We limit its power and use short moves to get free |
| Different lights changed the colours | We adjust the colours at each place |

<p align="right"><a href="#contents">⬆️ Back to contents</a></p>

---

<p align="center"><img src="https://img.shields.io/badge/09-OBSTACLE_MANAGEMENT-6d28d9?style=for-the-badge&labelColor=2e1065" height="46" alt="Section 9: Obstacle Management"></p>

<a id="driving"></a>

## 9. Obstacle Management

Here we explain how Sami drives each challenge. This page shows the idea and the reason of each step. The [technical guides](src/README.md) add the real code.

| | [🔓 Open Challenge](#open-logic) | [🚨 Obstacle Challenge](#obstacle-logic) |
| --- | --- | --- |
| **Idea** | Drive straight and turn 90° when a corner arrives | Find each sign, learn its colour, remember it and plan around it |
| **Needs** | Gyroscope, LiDAR, and the camera only at the start | All of Sami's senses |

<a id="nodes"></a>

### 9.1 How the program works

Many small programs (nodes) work at the same time. The sensors send information, **one strategy node decides**, and other nodes turn that decision into movement.

<p align="center"><img src="other/media/strategy/program-nodes.png" width="100%" alt="The sensors send information, the strategy node decides, and other nodes move the car"></p>

The strategy only asks for a **speed** and a **turn**. It does not need to know how the motor or servo work, so we can change them without rewriting the strategy. The names of all the nodes are in the [software guide](src/README.md#architecture).

> [!NOTE]
> ⚖️ **Why compressed camera pictures instead of raw ones?**<br>
> With the Raspberry Pi busy, almost no raw pictures arrived.

<a id="open-logic"></a>

### 9.2 Open Challenge

**The problem:** the inner walls move before each round. Sami has no map of the track and does not know exactly where it is.

> [!TIP]
> **Our idea:** drive straight, and turn 90° when the track shows that a corner has arrived. After 12 corners (3 laps), stop.

#### 🗺️ The whole Open in one diagram

Green: start and end · blue: something Sami does · yellow: a question.

<p align="center"><img src="other/media/strategy/open-flow.png" width="100%" alt="Block diagram of the Open: stand still, find the direction, go straight, turn when three answers are yes, finish after 12 corners"></p>

<details>
<summary><b>🔁 The states of the Open program, and why each one exists</b></summary>

| State | What Sami does | Why it exists |
| --- | --- | --- |
| `CALIBRATE` | Stays still 0.3 s | The gyroscope shows a small turn even when still, and the rules only allow measuring it after Start |
| `DETECT_DIRECTION` | Looks at the floor lines | Nobody tells the car which way to drive |
| `FOLLOW` | Drives straight | It is most of the track |
| `TURN` | Turns to the new direction | The car cannot turn sharply, so the turn has its own rule |
| `FINISH` | Drives slowly back | The round must end stopped in the start section |
| `DONE` | Stands still | The round is over |

</details>

#### 🧭 Step 1 · Which way do we go?

<table width="100%">
  <tr>
    <td width="50%" align="center"><img src="other/media/strategy/open-direction.png" width="100%" alt="Blue looks longer means counter-clockwise; orange means clockwise"></td>
    <td width="50%">First, Sami stays still for a moment. It measures the gyroscope's error and the distance to the wall in front, which it will use at the end to know where to stop.<br><br>Then the camera looks at the floor, which has a <b>blue</b> and an <b>orange</b> line: the one that <b>looks longer</b> tells the direction. Several pictures must agree. If the camera cannot decide in 1 s, Sami takes counter-clockwise and lets the LiDAR check it.</td>
  </tr>
</table>

> [!NOTE]
> Once, a reflection hid the blue line and the car went the wrong way. Now the LiDAR double-checks before the first corner, and Sami changes direction if the camera was wrong.

#### ➡️ Step 2 · Go straight

<table width="100%">
  <tr>
    <td width="50%" align="center"><img src="other/media/strategy/open-straight.png" width="100%" alt="Sami keeps a goal direction and 50 cm from the inner wall"></td>
    <td width="50%">Sami keeps a <b>goal direction</b>. If it points away from it, it turns back a little.<br><br>It also tries to stay <b>50 cm</b> from the inner wall (less in a narrow lane). And if it is already turning, it steers more gently so it does not wobble from side to side.<br><br>Because the gyroscope slowly loses accuracy, the LiDAR uses the straight inner wall to correct it.</td>
  </tr>
</table>

#### ↩️ Step 3 · When should it turn?

This is the most delicate decision: turning **too early** hits the inner wall, and turning **too late** hits the outer one. So Sami turns only when the answer to **three questions** is *yes*:

| Question | Why it asks it |
| --- | --- |
| Have I driven **25 cm** since the last corner? | So it does not count the same corner twice |
| Is the wall in front **1.19 m** away or closer? | It means the corner is near |
| Has the **inner wall ended**? | It means there is space to turn |

<p align="center"><img src="other/media/open/corner-moments.png" width="100%" alt="Before the corner, at the decision and while turning"></p>
<p align="center"><sub>Left: not yet. Middle: three times yes. Right: turning. Blue dots: LiDAR. Orange: distance ahead. Green: distance to the inner wall. This is our simulation, using the same decision code as the car.</sub></p>

The wheels turn as far as they can. Sami stops turning a little **before** reaching 90° (about 17° before), because the straight rule finishes the turn.

#### 🏁 Step 4 · Finish

<table width="100%">
  <tr>
    <td width="50%" align="center"><img src="other/media/strategy/open-finish.png" width="100%" alt="Sami stops when the front distance is about the same as at Start"></td>
    <td width="50%">After <b>12 corners</b> it slows down and drives until the front wall is about as far as it was at the start.<br><br>It waits until it points straight before braking: braking with the wheels turned made it roll into the inner wall. Then it stops.</td>
  </tr>
</table>

---

💻 [Technical guide and code of the Open](src/OPEN_CHALLENGE/README.md)

---

<a id="obstacle-logic"></a>

### 9.3 Obstacle Challenge

**The problem:** the signs are in different places every round. Sami has to pass each one on the correct side, drive three laps and park.

> [!TIP]
> **Our idea:** find each sign, learn its colour, remember it and draw a path that passes it on the correct side.

<a id="pass-sides"></a>
<p align="center"><img src="other/media/strategy/pass-sides.png" width="100%" alt="Red is passed on its right, green on its left, an unknown colour from the middle"></p>
<p align="center"><sub>Our drawing, with Sami driving counter-clockwise.</sub></p>

#### 🗺️ The whole Obstacle in one diagram

Green: start and end · blue: something Sami does · yellow: a question.

<p align="center"><img src="other/media/strategy/obstacle-flow.png" width="100%" alt="Block diagram of the Obstacle: find the direction, leave the parking space, look, remember, plan and follow for three laps, then park"></p>

Steps 3 to 6 happen **all the time** while Sami drives. And in any of them, safety comes first (see [when something goes wrong](#obstacle-problems)).

> [!NOTE]
> ⚖️ **Why planning a path instead of only following the walls?**<br>
> Following the walls cannot keep the car on one chosen side of a sign.

<details>
<summary><b>🔁 The states of the Obstacle program, and why each one exists</b></summary>

| State | What Sami does | Why it exists |
| --- | --- | --- |
| `SETUP` | Measures the gyroscope error and finds the direction | Everything after depends on both |
| `LOT_EXIT` | Leaves the parking space | One turn is impossible there |
| `RUN` | Drives the three laps | It is the main part of the round |
| `PARK` | Parks | A different job: slow, backwards and by centimetres |
| `WAIT_SENSOR` | Stays still while data is old | It must not drive blind |
| `FAULT` | Stops after 180 s | The time limit of the rules |
| `STOP` | Stands still | The round is over |

</details>

#### 🧭 Step 1 · Which way do I go?

If Sami starts in the lane, it compares what the LiDAR sees with the walls it would expect in each direction. If it starts in the parking space, the wall right next to it tells the direction. All our decisions are written for **one** direction; in the other one, Sami "mirrors" what it sees and swaps red and green, so we only have one set of rules.

#### 🅿️ Step 2 · Leave the parking space

There are only about 2.6 cm free on each side of the car, so one turn is not enough. Just like leaving a very tight parking spot, Sami moves **forward and backward several times** with the wheels fully turned. These are the moves of our tested command:

<table width="100%">
  <tr><th>Move</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th></tr>
  <tr><td><b>Wheels</b></td><td align="center">↖️ away from the wall</td><td align="center">↗️ toward the wall</td><td align="center">↖️ away</td><td align="center">↗️ toward</td><td align="center">↖️ away</td><td align="center">↗️ toward</td><td align="center">⬆️ straight</td></tr>
  <tr><td><b>Drive</b></td><td align="center">forward</td><td align="center">back</td><td align="center">forward</td><td align="center">back</td><td align="center">forward</td><td align="center">back</td><td align="center">back</td></tr>
  <tr><td><b>Time</b></td><td align="center">0.25 s</td><td align="center">0.3 s</td><td align="center">0.25 s</td><td align="center">0.3 s</td><td align="center">0.25 s</td><td align="center">0.3 s</td><td align="center">0.2 s</td></tr>
</table>

Each move lasts a fixed time, and the rear sensor can end a backward move early if Sami gets too close behind.

<p align="center"><img src="other/media/chart-lot-exit.svg" width="80%" alt="How much the car turns after each move"></p>
<p align="center"><sub>Recorded on the real car: after seven short moves it had turned 77°.</sub></p>

#### 👀 Step 3 · Find the signs

<table width="100%">
  <tr>
    <th width="33%">📡 The LiDAR looks for…</th>
    <th width="33%">📷 The camera looks for…</th>
    <th width="34%">🤝 Both must agree</th>
  </tr>
  <tr>
    <td><b>A small object on its own</b>, between 1.5 and 12 cm wide. Walls are much bigger.</td>
    <td><b>A red or green shape that is taller than wide.</b> A line on the floor is flat; a sign stands up.</td>
    <td>The colour only counts when both find something in the same direction. If red and green claim the same object, Sami believes neither: it is better not to know than to be wrong.</td>
  </tr>
</table>

<a id="one-sign"></a>

**Key idea ⭐:** Sami has two different "eyes"

| |  LiDAR |  Camera |
| -------- | -------- | -------- |
| **It knows** | **Where** something is | **What colour** it is |
| **It does not know** | The colour | The exact distance |

So Sami often knows **that** a sign is there before it knows **which colour** it is. In our simulator you can see that moment: first a **grey line** means *"there is a sign"*, and then a **green line** means *"it is green"*.

<p align="center"><img src="other/media/strategy/grey-to-colour.png" width="100%" alt="Three moments in the simulator: nothing, a grey line for a sign without colour, and a green line once the camera sees it"></p>

The same detector with the **real camera**: it draws a box around each sign it recognises.

<p align="center"><img src="other/media/strategy/real-camera-signs.jpg" width="55%" alt="Real camera picture with a green sign and a red sign boxed"></p>

#### 🧠 Step 4 · Remember them

The camera stops seeing a sign before the car has passed it, so Sami needs memory. The rules only put signs in fixed places, so Sami fills in a kind of **seating chart**. On laps 2 and 3, Sami already knows where every sign it saw is.

<p align="center"><img src="other/media/strategy/sign-memory-steps.png" width="100%" alt="The seats, a sign seen twice marked with a question mark, and the colour by votes"></p>
<p align="center"><sub>Our drawing; the three signs are only an example.</sub></p>

#### ✏️ Step 5 · Plan the path

The car cannot turn sharply, so if it waits until a sign is close, it has no room left. That is why Sami **draws its path in advance**: it passes each sign on its side, as in [the drawing above](#pass-sides), with about **25 cm** between the middle of the sign and the middle of the car. In corners, Sami tries several path shapes with a virtual copy of itself and keeps the safest one.

In one real round Sami passed **19 of 19 signs** on the correct side, as it recorded itself: [see that round step by step](#results).

#### 🛞 Step 6 · Follow the path

Many times per second, Sami asks itself four things and moves the steering with the answers, driving slowly, at about 0.3 m/s.

<table width="100%">
  <tr>
    <th width="25%">↪️ Does the path bend just ahead?</th>
    <th width="25%">↔️ Am I beside it?</th>
    <th width="25%">🧭 Am I pointing the wrong way?</th>
    <th width="25%">🔄 Am I already turning fast?</th>
  </tr>
  <tr>
    <td align="center">Start turning a little early</td>
    <td align="center">Go back to the line</td>
    <td align="center">Point along the line again</td>
    <td align="center">Steer more gently, so it does not swing</td>
  </tr>
</table>

And this is how its plan changes, seen from above:

<p align="center"><img src="other/media/obstacle/mind-moments.png" width="100%" alt="Unknown sign, red sign with a new path, passing it"></p>
<p align="center"><sub>① It remembers a sign it does not know yet (<b>?</b>). ② The camera sees <b>red</b> and the purple path moves. ③ It passes it. This is a simulation, and its yellow camera area is the narrower one of our previous camera.</sub></p>

<a id="obstacle-problems"></a>

#### ⚠️ When something goes wrong

| If Sami... | It... |
| --- | --- |
| 🧱 is about to hit something | stops, reverses and tries again |
| 🛞 asks to turn but does not turn | stops for a moment and centres the wheels |
| ⏳ receives old information from a sensor | waits: it must not drive blind |
| 📷 stops receiving the camera | continues with the colours it remembers |
| ⏱️ reaches three minutes | stops |

> [!WARNING]
> **Risk:** a sensor stops sending data.<br>
> **What we do:** The car waits, or uses the colours it remembers, as the table above says.

#### 🅿️ Step 7 · Park

Our first idea was to **plan** about 14 tiny moves. On the real car it failed: the motor cannot go that slowly, and the car rolls a few centimetres more at each stop. The new way has two parts:

```mermaid
flowchart LR
  A["Drive past<br/>the space"] -->|"LiDAR position"| B["Reverse<br/>turning"]
  B -->|"gyroscope angle<br/>or safety limit"| C["Reverse straight<br/>into the space"]
  C -->|"safety limit"| D["Final small moves<br/>to straighten"]
  D -->|"fixed times"| E(["Stop"])
  classDef sensor fill:#dbeafe,stroke:#1d4ed8,color:#111827
  classDef timed fill:#fef08a,stroke:#a16207,color:#111827
  classDef edge fill:#dcfce7,stroke:#15803d,color:#111827
  class A,B,C sensor
  class D timed
  class E edge
```

The first three moves (🔵) **end when the sensors say so**: the arrow after each one shows what ends it. The final small moves (🟡) last **fixed times** that we tested on the car.

> [!NOTE]
> ⚖️ **Why entry moves that end on a sensor instead of only timed moves?**<br>
> The car rolls a different distance each time, so a move that only lasts a fixed time ends in a different place. The last small moves are still timed.

> [!WARNING]
> **Risk:** parking clockwise does not work yet. It is our biggest open problem.<br>
> **What we do:** We tested the parking driving counter-clockwise, and clockwise parking is the next thing to finish.

<p align="center"><img src="other/media/obstacle/sim-parking.gif" width="70%" alt="Parking in the simulator"></p>
<p align="center"><sub>Parking in the simulator</sub></p>

---

💻 [Technical guide and code of the Obstacle](src/OBSTACLE_CHALLENGE/README.md)

<p align="right"><a href="#contents">⬆️ Back to contents</a></p>

---

<p align="center"><img src="https://img.shields.io/badge/10-ASSEMBLY_INSTRUCTIONS-6d28d9?style=for-the-badge&labelColor=2e1065" height="46" alt="Section 10: Assembly Instructions"></p>

<a id="assembly"></a>

## 10. Assembly Instructions

Every step is a 3D drawing: the **coloured** or dark piece is the one you add, and grey is what is already there. Steps 2 and 3 are **seen from below**, with the front at the bottom. In those two, the base, the servo and the steering pieces of the kit come from our 3D model; the **rods, motor, axle and gears are simple shapes** that we placed using a photo of the real car. All the screws are in the [bill of materials](#bom).

<table>
  <tr>
    <th width="16%">Step</th>
    <th width="40%">Drawing</th>
    <th width="44%">What to do</th>
  </tr>
  <tr>
    <td align="center"><b>1 · Base</b></td>
    <td align="center"><img src="v-photos/assembly/step-1.png" width="300" alt="Base plate"></td>
    <td>Start with the printed base. Its lower end is the front.</td>
  </tr>
  <tr>
    <td align="center"><b>2 · Steering</b></td>
    <td align="center"><img src="v-photos/assembly/step-2.png" width="250" alt="3D drawing from below: servo, steering pieces and rods"></td>
    <td>Screw the fixed part of the steering to the base and add the two moving pieces at its sides; they must turn freely. Join them with the long rod (use the hole closer to the wheel). Mount the servo <b>upright</b> and connect one short rod to each side. Add the wheel hubs with their bearings.</td>
  </tr>
  <tr>
    <td align="center"><b>3 · Motor and axle</b></td>
    <td align="center"><img src="v-photos/assembly/step-3.png" width="250" alt="3D drawing from below: motor, rear axle and two equal gears"></td>
    <td>Screw the motor holder to the base and the motor to it. Pass the axle through two bearings and lock it with two rings. If it wobbles, add the printed spacers. Join motor and axle with the two equal gears.</td>
  </tr>
  <tr>
    <td align="center"><b>4 · Wheels</b></td>
    <td align="center"><img src="v-photos/assembly/step-4.png" width="300" alt="The four wheels"></td>
    <td>Put a silicone tyre on each printed rim and fit the four wheels.</td>
  </tr>
  <tr>
    <td align="center"><b>5 · Box</b></td>
    <td align="center"><img src="v-photos/assembly/step-5.png" width="300" alt="Electronics box going over the servo"></td>
    <td>Fix the electronics box on the base, over the servo.</td>
  </tr>
  <tr>
    <td align="center"><b>6 · Raspberry Pi</b></td>
    <td align="center"><img src="v-photos/assembly/step-6.png" width="300" alt="Raspberry Pi going on the box"></td>
    <td>Screw the Raspberry Pi to one side of the box.</td>
  </tr>
  <tr>
    <td align="center"><b>7 · Control board</b></td>
    <td align="center"><img src="v-photos/assembly/step-7.png" width="300" alt="Control board going on the box"></td>
    <td>Screw the control board to the other side.</td>
  </tr>
  <tr>
    <td align="center"><b>8 · LiDAR</b></td>
    <td align="center"><img src="v-photos/assembly/step-8.png" width="300" alt="LiDAR going on the front"></td>
    <td>Screw the LiDAR to the lower front end. It must be <b>level</b>.</td>
  </tr>
  <tr>
    <td align="center"><b>9 · Camera</b></td>
    <td align="center"><img src="v-photos/assembly/step-9.png" width="300" alt="Camera support and camera going on"></td>
    <td>Mount the camera support behind the LiDAR, fix the camera and connect its ribbon.</td>
  </tr>
</table>

**Before the first drive:** keep the wheels in the air, centre the servo so the front wheels point straight, check both sides with [`steer_calibration.py`](tools/steer_calibration.py) and follow [how to run our code](#run).

<p align="right"><a href="#contents">⬆️ Back to contents</a></p>

---

<p align="center"><img src="https://img.shields.io/badge/11-TESTING_AND_RESULTS-6d28d9?style=for-the-badge&labelColor=2e1065" height="46" alt="Section 11: Testing And Results"></p>

<a id="results"></a>

## 11. Testing and Results

We try each change first in our **simulation lab**, where we can run many tracks quickly. If it is better, we try it on new tracks, then in the **Gazebo** simulator, and finally on the **car**. If it is not better, we drop it and write down why. Every time we upload code, GitHub builds it and runs automatic tests.

| Test on the real car | Result |
| --- | --- |
| **Open Challenge**, 3 laps (with the previous gears) | about 30 s |
| **Obstacle from the parking space**, 3 laps and parking | 106 s, 19 of 19 signs correct, partly parked |

These rounds had no official judge. In our simulation lab, with the code in this repository, **100 of 100** rounds without parking and **88 of 100** with parking were correct (that lab parks in a different way from the real car).

<p align="center"><img src="other/media/real-round.png" width="100%" alt="One real Obstacle round step by step: leaving the parking space, three laps with every sign passed on the correct side, and parking"></p>

**What we learned.** Half of our crashes came from the steering, not from the strategy: comparing what we **asked** with what the car **did** helped us find it. Our real limits were the camera and the motor's minimum speed. And a version we have tested is worth more than a newer one we have not.

📄 [How we got each result](other/evidence/README.md) · [Test plan, rules check and timeline](other/docs/testing-and-journal.md) · [Engineering journal (PDF)](other/Renkay-engineering-journal.pdf)

<p align="right"><a href="#contents">⬆️ Back to contents</a></p>

---

<p align="center"><img src="https://img.shields.io/badge/12-PERFORMANCE_VIDEOS-6d28d9?style=for-the-badge&labelColor=2e1065" height="46" alt="Section 12: Performance Videos"></p>

<a id="videos"></a>

## 12. Performance Videos

<table width="100%">
  <tr>
    <th width="50%"> Open Challenge</th>
    <th width="50%"> Obstacle Challenge</th>
  </tr>
  <tr>
    <td align="center"><a href="https://www.youtube.com/watch?v=tsB4a0l5X2I"><img src="https://img.youtube.com/vi/tsB4a0l5X2I/hqdefault.jpg" width="420" alt="Open Challenge video"></a></td>
    <td align="center"><a href="https://www.youtube.com/watch?v=63x4dT2rv1Y"><img src="https://img.youtube.com/vi/63x4dT2rv1Y/hqdefault.jpg" width="420" alt="Obstacle Challenge video"></a></td>
  </tr>
  <tr>
    <td align="center"><a href="https://www.youtube.com/watch?v=tsB4a0l5X2I">▶️ Watch on YouTube</a></td>
    <td align="center"><a href="https://www.youtube.com/watch?v=63x4dT2rv1Y">▶️ Watch on YouTube</a></td>
  </tr>
</table>

<p align="right"><a href="#contents">⬆️ Back to contents</a></p>

---

## Licence

Our code is under the [MIT licence](LICENSE). The LiDAR driver (LDROBOT), the control board driver (based on Hiwonder's, used with their permission) and some 3D files come from other authors: see where each piece comes from below.

<a id="credits"></a>

<details>
<summary><b>Where each piece comes from (credits)</b></summary>

- **Car and simulation code**: Renzo Damian and the Renkay team (WRO 2026, Future Engineers).
- **Meshes of the car** (`src/robotek_description/meshes/*.stl`): designed by the Renkay team, published with its permission.
- **Mat texture** (`src/robotek_gazebo/models/robotek_game_mat/materials/textures/mat.png`): our own drawing,
  generated with `tools/make_mat_texture.py`. It contains no WRO artwork or logos. The field measurements follow
  the public rules of the challenge.
- **Tools**: [ROS 2 Jazzy](https://docs.ros.org/en/jazzy/), [Gazebo Harmonic](https://gazebosim.org/),
  [ros_gz](https://github.com/gazebosim/ros_gz), [RoboStack](https://robostack.github.io/) for macOS.
- **LD19 LiDAR driver** (`src/ldlidar_stl_ros2/`): copy of
  [LDROBOT's ldlidar_stl_ros2](https://github.com/ldrobotSensorTeam/ldlidar_stl_ros2) (commit `bf668a8`), MIT licence,
  Copyright (c) 2020 SHENZHEN LDROBOT CO., LTD. Its `LICENSE` and the notices in each file are intact; only the two
  build fixes of `src/robotek_hardware/patches/ldlidar_stl_ros2-build.patch` were applied
  (see `src/ldlidar_stl_ros2/NOTICE-RENKAY.md`).
- **RRC Lite board driver** (`src/rrc_lite_driver/`, `src/rrc_lite_msgs/`): based on
  [Hiwonder MentorPi](https://github.com/Hiwonder/MentorPi) (commit `fb6d9969`). Included with Hiwonder's permission,
  confirmed by the author of the repository. The original code declares no licence; the changes of the Renkay team
  are under MIT. See the `NOTICE.md` of each folder.
- **Camera of the real car**: the node `camera_publisher` of `src/robotek_hardware` is the team's (MIT).

WRO® is a trademark of the World Robot Olympiad Association. This project is not affiliated with the WRO.

#### Pictures from other authors

Used only to show the parts and explain how they work. They belong to their authors and our licence does not cover them.

* Part pictures of the bill of materials (Raspberry Pi 5, RRC Lite, LiDAR and adapter, battery, servo, motor, tyres, wires and cable) and the LiDAR drawing with its measures: collected by the team for its earlier documentation from shops and makers. We removed their background.
* Camera: Camera Module 3 photo from the [Raspberry Pi documentation](https://github.com/raspberrypi/documentation) (CC BY-SA 4.0), cropped to the Wide model, background removed.
* VL53L0X module: picture from [ESPBoards](https://www.espboards.dev/sensors/vl53l0xv2/), background removed.
* Drawing of the two gears: from our earlier documentation.
* The competition mat in our drawings is redrawn by us to look like the official one.

**Check the permission for these pictures before making the repository public.**

#### CAD files from other makers

* [`models/steering_kit`](models/version-12/steering-kit/README.md): steering parts of the Hiwonder MentorPi A1 kit, exported from the STEP that Hiwonder's support sent. The design is Hiwonder's.
* [`models/full_assembly`](models/version-12/full-assembly/README.md): our car's assembly, which includes Hiwonder's model of the RRC Lite and Raspberry Pi's model of the camera module.

* The pictures in [`models/version-12`](models/README.md) were rendered by us from our STL files and from that assembly. Those of the whole car show the makers' models too.

Both were downloaded from our coach's [parts list](https://www.renzodamian.com/learn/open-strategy/piezas-del-coche/). The licence of this repository does not cover the makers' designs. Permission to redistribute them has not been checked: **check it before making the repository public.**

</details>

