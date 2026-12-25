<div align="center">

# CyberdeckHAT

**A pocket cyberdeck built around the Raspberry Pi 5: one board, one keyboard, one screen, 24.8 mm thick.**

<p>
  <img src="https://img.shields.io/badge/Raspberry%20Pi-5-c51a4a?style=flat-square&logo=raspberrypi&logoColor=white" alt="Raspberry Pi 5" />
  <img src="https://img.shields.io/badge/PCB-4%20layers-1f883d?style=flat-square" alt="4 layers" />
  <img src="https://img.shields.io/badge/EasyEDA%20Pro-design-2f6feb?style=flat-square" alt="EasyEDA Pro" />
  <img src="https://img.shields.io/badge/Case-3D%20printed-d97757?style=flat-square" alt="3D printed case" />
  <img src="https://img.shields.io/badge/Status-not%20built%20yet-8250df?style=flat-square" alt="Not built yet" />
</p>

**English** · [Tiếng Việt](README.vi.md)

<p>
  <a href="#whats-on-the-board">Board</a> ·
  <a href="#from-bare-board-to-finished-machine">Build</a> ·
  <a href="#the-3d-printed-case">Case</a> ·
  <a href="#guides">Guides</a> ·
  <a href="#files">Files</a> ·
  <a href="#safety">Safety</a> ·
  <a href="#status">Status</a>
</p>

<br />

<img src="docs/images/hero.jpg" alt="CyberdeckHAT in its case, front and back" width="820" />

<br />

<sub><em>Rendered from the real board, Pi 5 and case files, with a photo of a real Q20 keyboard. The text on the screen is an illustration.</em></sub>

</div>

<br />

> CyberdeckHAT plugs straight onto a Raspberry Pi 5 and turns it into a handheld computer: 4 inch screen, BlackBerry Q20 keyboard with trackpad, battery with uninterrupted charging, speaker and headphone jack. The board sits directly on the Pi's USB ports, with no riser in between, so the whole machine stays 92 × 143.8 × 24.8 mm.

## What's on the board

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/images/board_front_back.jpg" alt="Front and back of the board" /><br />
      <strong>86 × 137 mm, 328 parts</strong><br />
      <sub>Every part is on the back, so the front stays flat for the screen and keyboard</sub>
    </td>
    <td align="center" width="50%">
      <img src="docs/images/board_3d.jpg" alt="3D view of the board" /><br />
      <strong>Hand-routed, 45° corners</strong><br />
      <sub>Signal, ground, ground, signal. No autorouter</sub>
    </td>
  </tr>
</table>

| Block | Details |
|---|---|
| **Screen** | HXR401 4 inch, 480 × 480, driven over the Pi's 18-bit DPI port |
| **Input** | BlackBerry Q20 keyboard and trackpad, power and volume buttons |
| **Battery** | two separate 1S LiPo cells (605080, 3000 mAh), protected and balanced on the board |
| **Charging** | USB-C PD at 9 V, BQ25792 power path: plug or unplug without a reboot |
| **5 V supply** | TPS566235 buck and TPS259470 eFuse with over-voltage, over-current and reverse-current protection |
| **Audio** | USB sound (CM108B), 3.5 mm jack that mutes the speaker, NS4150B amplifier |
| **USB** | CH334 hub, one spare port inside |
| **Controller** | RP2040: power, battery, keyboard, trackpad |

## From bare board to finished machine

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/images/board_on_pi5.jpg" alt="Board mounted on a Raspberry Pi 5" /><br />
      <strong>1. On the Pi 5</strong><br />
      <sub>Direct plug-in, clear of the Active Cooler</sub>
    </td>
    <td align="center" width="50%">
      <img src="docs/images/front_stack.jpg" alt="Keyboard behind the front frame, screen in front of it" /><br />
      <strong>2. Screen and keyboard</strong><br />
      <sub>Both cables pass through slots in the board</sub>
    </td>
  </tr>
</table>

<p align="center">
  <img src="docs/images/exploded_front.jpg" alt="Exploded view" width="900" /><br />
  <strong>3. The whole stack</strong>
</p>

<table>
  <tr><td>1</td><td>front frame</td><td>5</td><td>brass and nylon standoffs</td><td>9</td><td>two 605080 cells</td></tr>
  <tr><td>2</td><td>screen</td><td>6</td><td>printed posts</td><td>10</td><td>speaker, optional fan</td></tr>
  <tr><td>3</td><td>Q20 keyboard</td><td>7</td><td>Pi 5 with Active Cooler</td><td>11</td><td>side buttons</td></tr>
  <tr><td>4</td><td>CyberdeckHAT</td><td>8</td><td>battery cover</td><td>12</td><td>rear case</td></tr>
  <tr><td>13</td><td>screws</td><td>14</td><td>air guide</td><td></td><td></td></tr>
</table>

<p align="center">
  <img src="docs/images/ports.jpg" alt="Ports of the finished machine" width="900" /><br />
  <strong>4. Closed, with every Pi port reachable</strong>
</p>

## The 3D-printed case

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/images/step1_printed_parts.jpg" alt="The six printed parts of the case" /><br />
      <strong>Six files, no supports</strong><br />
      <sub>PETG, at most about 81 g of plastic. Five small test pieces check the fit first</sub>
    </td>
    <td align="center" width="50%">
      <img src="docs/images/air_guide.jpg" alt="Air guide over the fins of the Active Cooler" /><br />
      <strong>Air guide inside</strong><br />
      <sub>Sits over the fins of the Active Cooler, held between the Pi and the board</sub>
    </td>
  </tr>
</table>

The board sits right above the cooler, so with nothing in between the fan sucks its own hot air back in. The air guide closes that way back and sends the hot air out through the honeycomb on the right edge. In the simulation, the air entering the cooler's fan is then only about 8 °C warmer than the room.

<p align="center">
  <img src="docs/images/airflow_en.jpg" alt="Cut through the cooler: where the hot air goes without and with the air guide" width="760" /><br />
  <sub>Calculated for 12 W of heat, not measured on a real machine yet</sub>
</p>

### Airflow simulation

Same case, same fans and same heat; only the air guide differs. Cool air enters at the top edge and beside the buttons, hot air leaves at the right edge and through the rear fan.

<p align="center">
  <img src="docs/images/airflow3d_en.jpg" alt="3D air paths through the machine, coloured by temperature, without and with the air guide" width="900" />
</p>

<p align="center">
  <img src="docs/images/airflow_top_en.jpg" alt="Temperature and air direction in a cut through the cooler fins" width="820" />
</p>

## Guides

The guides are in Vietnamese.

| Guide | What it covers |
|---|---|
| [Ordering](docs/ordering.md) | JLCPCB settings, scarce parts, replacements, what not to fit |
| [Soldering and first power-up](docs/bringup.md) | every measurement, in order, before a Pi is connected |
| [Batteries](docs/battery.md) | which cells to buy, wiring, protection tests |
| [Flashing the RP2040](docs/flashing.md) | SWD and USB, with a picture of every contact point |
| [Writing your own firmware](docs/firmware-notes.md) | pin table, key matrix, twelve safety rules |
| [Raspberry Pi setup](docs/pi-setup.md) | `config.txt`, screen, power settings |
| [Assembling the case](docs/assembly.md) | printing and assembly, step by step with pictures |
| [EMC notes](docs/emc.md) | what was checked, what a lab still has to measure |

## Files

```
hardware/   schematic.pdf, Gerber, parts list, assembly drawing, EasyEDA Pro project
case/       print/ (STL), test_fit/ (small test pieces), step/, source/ (CadQuery)
firmware/   RP2040 firmware
docs/       guides and pictures
```

To open the design, import `hardware/easyeda/CyberdeckHAT.epro2` in EasyEDA Pro.

## Safety

> [!WARNING]
> This machine contains lithium batteries. Use **two separate 1S cells** with their own protection, rated for 2 A charging. Never connect a 2S pack. Measure the polarity of every cell before plugging it in: this connector has no standard polarity. Unplug USB-C before connecting or removing a battery.

- Do the measurements in [bringup.md](docs/bringup.md) before connecting a Pi or a battery.
- The RP2040 keeps the Pi powered. Shut the Pi down before flashing it.
- Do not plug a power supply into the Pi's own USB-C port while it sits on this board.

## Status

The design is finished and checked on the computer. **No board has been manufactured, no case has been printed and nothing has been measured.** Treat the first build as a prototype.

| Checked | How |
|---|---|
| Design rules | EasyEDA Pro rule check, 0 errors |
| Current, voltage drop, heat | calculated on the real copper |
| Fit | 3D collision check against the Pi 5 with Active Cooler |
| Case | no collisions, prints without supports |
| Airflow in the case | simulated with and without the air guide |

| Still to do | |
|---|---|
| Firmware | in development, see `firmware/` |
| First board | order, solder, measure |
| EMC, battery and safety approval | needed before anyone sells it |

<table>
  <tr>
    <td align="center" width="50%"><img src="docs/images/heat_map.jpg" alt="Calculated board temperature" /><br /><sub>Calculated temperature</sub></td>
    <td align="center" width="50%"><img src="docs/images/layers.jpg" alt="Copper layers" /><br /><sub>Copper layers</sub></td>
  </tr>
</table>

## Credits

- Key matrix cross-checked with [solderparty/i2c_puppet](https://github.com/solderparty/i2c_puppet) (MIT).
- Inspired by [HackberryPi 5](https://github.com/ZitaoTech/HackberryPi5) and other handheld Pi projects.
- Board drawn with [EasyEDA Pro](https://pro.easyeda.com), case with [CadQuery](https://github.com/CadQuery/cadquery).

## License

[MIT](LICENSE). Library parts and 3D models made by others keep their own terms.
