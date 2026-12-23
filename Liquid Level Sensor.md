# Liquid Level Sensor Zigbee Device User Manual

The Liquid Level Sensor is a Zigbee device for liquid level monitoring. It uses up to four float senders (stems) to report the liquid level of containers, such as the water buckets of a plant watering system.

> [!NOTE]
> The files that this manual refers to are in the [Parts](./Parts), [Gerbers](./Gerbers), [Guides](./Guides), [Binaries](./Binaries) and [Integrations](./Integrations) folders of this repository. To download them all, select `Code` and then `Download ZIP` on the [repository page](https://github.com/ByteZoo-Automations/liquid-level-sensor).

> [!WARNING]
> The Liquid Level Sensor is a do-it-yourself design. The assembled device has not been tested or certified against any safety, radio or other regulatory standard. It is a refill and maintenance aid, not a safety device: a float can stick, a stem or its cable can fail, and while a stem fault is reported the level keeps its last value, so the device can show a level that is no longer true or stop working without notice. It is not a leak, overflow or dry-run protection. Do not rely on its readings alone to protect people, plants, pumps or property, and do not let a reading be the only thing that starts or stops a pump or a valve. The controller is not waterproof and belongs in a dry place. The device is meant for water and plant nutrient solutions and is not built for fuel or other flammable liquids. Build and use it at your own risk.

## Bill of Materials

The Liquid Level Sensor Zigbee Device consists of the following parts:

* 1x: Waveshare ESP32-C6-Zero (without pin headers, it is soldered flat onto the PCB using its castellated edge pads)
  * [Waveshare ESP32-C6-Zero](https://www.waveshare.com/esp32-c6-zero.htm)
  * [Waveshare ESP32-C6-Zero (Amazon)](https://www.amazon.com/Waveshare-Development-ESP32-C6FH4-Processors-Frequency/dp/B0CZKM6HVH)
* 4x: Thick Film Resistor 240Ω 1% 1/8W (SMD, 0805)
  * [RC0805FR-07240RL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07240RL/727761)
* 2x: Thick Film Resistor 100kΩ 1% 1/8W (SMD, 0805)
  * [RC0805FR-07100KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07100KL/730491)
* 5x: Ceramic Capacitor 100nF 50V X7R (SMD, 0805)
  * [KEMET C0805C104K5RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C104K5RACTU/411169)
* 4x: KUS SSL-12 Liquid Level Sender (Length: 12", Output: 240-33Ω, Mount: SAE 5-Hole Flange, Body: 316 Stainless Steel, Float: NBR)
  * [KUS SSL-12 (JKS02196)](https://www.fisheriessupply.com/kus-americas-sss-ssl-flanged-fuel-water-tank-sensor/jks02196)
* 4x: KUS FLS-U Under-Ring Adapter (SAE 5-Hole, Stainless Steel, Mounting Screws Included)
  * [KUS FLS-U (163303)](https://www.fisheriessupply.com/kus-americas-tank-sensor-under-inside-ring-mounting-adapter-for-threaded-or-flanged/163303)
* 4x: JST-XH Connector (Header, Through-Hole, Right Angle, 2-Pin, Male)
  * [S2B-XH-A-1](https://www.digikey.com/en/products/detail/jst-sales-america-inc/S2B-XH-A-1/9961922)
* 4x: JST-XH Connector Housing (Receptacle, 2-Pin, 0.098" (2.50mm))
  * [XHP-2](https://www.digikey.com/en/products/detail/jst-sales-america-inc/XHP-2/555485)
* 8x: JST-XH Crimp Contact (Socket, 22-28 AWG)
  * [SXH-001T-P0.6](https://www.digikey.com/en/products/detail/jst-sales-america-inc/SXH-001T-P0-6/527370)
* 1x: USB Charging Cable
  * [USB Fast Charging Cable](https://www.amazon.com/dp/B085SBKFJR)
* 1x: USB Power Adapter (5V, 0.5A or more)
* 4x: 26AWG Cable (2-Pin)
  * [BNTECHGO 26 Gauge Silicone Ribbon Cable 2P](https://www.amazon.com/dp/B09X49J9CN)
* 8x: Heat-Shrink Tubing (one piece for each cable joint)
* 4x: Flathead Screw M2.2x10mm
  * [Flathead Screw Set](https://www.amazon.com/dp/B0CJJLM8LX)
* 2x: 3D Printed Parts
  * [Controller_Base.3mf](./Parts/Controller_Base.3mf)
  * [Controller_Cover.3mf](./Parts/Controller_Cover.3mf) / [Controller_Cover_Handles.3mf](./Parts/Controller_Cover_Handles.3mf) (wall mount version)
* 1x: Custom PCB
  * [Liquid_Level_Sensor_Gerbers.zip](./Gerbers/Liquid_Level_Sensor_Gerbers.zip)
* 4x: Silicone Pads 6mm (Optional)

Before assembling the device, make sure you have all the required parts, including the 3D-printed parts and the custom PCB.

> [!NOTE]
> The 3D-printed parts do not require any special print configuration (Print Settings: 0.20mm Balanced, Infill: 15%, Nozzle: 0.4mm, Material: PLA), except that [Controller_Cover.3mf](./Parts/Controller_Cover.3mf) requires supports, since the connector opening and the USB-C slot have overhangs. For more information on ordering a custom PCB, see [Order Custom PCB](https://github.com/ByteZoo-Automations/guides/blob/main/Guides/Order%20Custom%20PCB.md).

> [!NOTE]
> The 12" `KUS SSL-12 Liquid Level Sender` fits a standard 5-gallon bucket (inside height 13.5"). The sender is available in other lengths: for another container, choose a length that leaves at least 1" (25 mm) between the lower end of the sender and the bottom of the container.

## Assembly Instructions

Here are the assembly instructions for each device component:

* Controller: First, solder the eleven 0805 parts onto the bottom side of the `Custom PCB`: the four `Thick Film Resistor 240Ω 1% 1/8W (SMD, 0805)` resistors (R1-R4, marked `2400`), the two `Thick Film Resistor 100kΩ 1% 1/8W (SMD, 0805)` resistors (R5, R6, marked `1003`), and the five `Ceramic Capacitor 100nF 50V X7R (SMD, 0805)` capacitors (C1-C5). Next, place the `Waveshare ESP32-C6-Zero` flat on the top side of the `Custom PCB` and solder its castellated edge pads (the PCB pads extend under the module pin holes, so the joints can also be soldered through the holes from the top). Then, solder the four `JST-XH Connector (Header, Through-Hole, Right Angle, 2-Pin, Male)` connectors (J1-J4) onto the `Custom PCB`. [Liquid Level Sensor Assembly.pdf](./Guides/Liquid%20Level%20Sensor%20Assembly.pdf) shows where each part sits (top side on page 1, bottom side on page 2). Insert the `Custom PCB` top side down into [Controller_Cover.3mf](./Parts/Controller_Cover.3mf), cover it with [Controller_Base.3mf](./Parts/Controller_Base.3mf), and secure both parts using four `Flathead Screw M2.2x10mm`. Attach four `Silicone Pads 6mm` to the bottom corners of the controller case.

* **Warning**: The following components require a specific orientation or position. Detailed instructions on how to position them on the board are provided in [Liquid Level Sensor Board Polarity.pdf](./Guides/Liquid%20Level%20Sensor%20Board%20Polarity.pdf).
  * Waveshare ESP32-C6-Zero (flat on the board, USB-C over the top edge, its `5V` pad at the pad marked by the silkscreen dot)
  * J1-J4 JST-XH Connectors (flat on the board, opening facing out over the bottom board edge; pin 1 at the silkscreen triangle is `GND`, pin 2 is the stem signal)
  * R1-R6 Resistors (the 240Ω resistors R1-R4 sit above the connector pins, the 100kΩ resistors R5 and R6 sit next to the capacitor C5; the two values must not be swapped)
  * Cable (`GND` to the pink lead of the stem, the stem signal to its black lead; check each cable with a multimeter before its first use)

* Cable: Crimp a `JST-XH Crimp Contact (Socket, 22-28 AWG)` onto each of the two wires at one end of a `26AWG Cable (2-Pin)` and push both contacts into a `JST-XH Connector Housing (Receptacle, 2-Pin, 0.098" (2.50mm))` until they lock. Join the two wires at the other end to the two leads of a `KUS SSL-12 Liquid Level Sender`: the wire that meets pin 1 (`GND`) to the pink lead, and the other wire to the black lead. Insulate each joint with a piece of `Heat-Shrink Tubing`. Repeat to create four stems with cables.

* Stem: The stem hangs from the lid of the container by its flange (SAE 5-hole pattern). On a standard 5-gallon bucket (pail) lid, mark the center of the opening halfway between the center of the lid and its rim, which leaves space between the stem and the pump. Cut the opening with a 1-1/2" (38mm) hole saw, then drill the five holes for the mounting screws around it with a 1/4" (6.35mm) drill bit, using the gasket of the `KUS SSL-12 Liquid Level Sender` as a template (the five holes are not evenly spaced, so the gasket, the flange and the ring fit only one way). Slide the gasket over the tube of the stem, lower the stem through the opening, hold a `KUS FLS-U Under-Ring Adapter` against the underside of the lid, and fasten the flange to the ring with the five mounting screws supplied with the ring. Tighten the screws evenly in a star pattern, without overtightening them. Repeat for all four stems.

Once the individual components are ready, follow these instructions to assemble the complete device:

* Device: Plug the cable of each stem into one of the connectors J1-J4 of the `Controller`. Plug the `USB Charging Cable` into the USB-C port of the `Waveshare ESP32-C6-Zero` and into the `USB Power Adapter (5V, 0.5A or more)`.

Make sure the following connections between the `Waveshare ESP32-C6-Zero` and each of the four `KUS SSL-12 Liquid Level Sender` components are correct:

| ESP32-C6-Zero | Liquid Level Sender |
|:-------------:|:-------------------:|
|      GND      |  Pink Lead (Ground) |
| GPIO0...GPIO3 | Black Lead (Signal) |

![Figure 1 (Device, PCB)](./Images/Device%20-%201.jpg)

![Figure 2 (Device, Assembled)](./Images/Device%20-%202.jpg)

## Device Software

* Flash Device Software: Flash the prebuilt firmware in the [Binaries](./Binaries) folder to the `Waveshare ESP32-C6-Zero` with `esptool` (`pip install esptool`). Connect the module with a USB-C data cable and run the following command from inside the folder (on Windows the port is a `COM` port):

```
python -m esptool --chip esp32c6 --port /dev/ttyACM0 --baud 460800 --before default-reset --after hard-reset write-flash @flash_args
```

> [!NOTE]
> If esptool cannot connect, hold the module's `BOOT` button while plugging in the cable, then run the command again. The Waveshare ESP32-C6-Zero can be flashed before or after it is soldered to the `Custom PCB`.

* Zigbee2MQTT: Use the [Liquid_Level_Sensor.mjs](./Integrations/Liquid_Level_Sensor.mjs) external converter in Zigbee2MQTT. Copy the file into the `external_converters` folder next to the Zigbee2MQTT `configuration.yaml` (create the folder if it does not exist), restart Zigbee2MQTT, and then pair the device. Zigbee2MQTT 2.11.0 and later loads external converters only when `enable_external_js` is set to `true` in the `advanced` section of `configuration.yaml`; new installations have it disabled.

* Home Assistant (ZHA): Use the [Liquid_Level_Sensor.py](./Integrations/Liquid_Level_Sensor.py) quirk (quirks v2) in the Zigbee Home Automation integration. Copy the file into the custom quirks folder set with `custom_quirks_path` in the `zha` section of `configuration.yaml`, restart Home Assistant, and then pair the device. The quirk is not needed when the device is connected through Zigbee2MQTT.

> [!NOTE]
> The external converter is written for Zigbee2MQTT 2.12.1 or later and the quirk for Home Assistant 2026.7 or later. In Home Assistant the entities are named `Liquid level 1` ... `Liquid level 4`, `Raw value 1` ... `Raw value 4`, `Stem fault 1` ... `Stem fault 4`, `Level empty`, `Level full` and `Stem type`, whether the device is connected through ZHA or through Zigbee2MQTT. In the Zigbee2MQTT device page the values appear as `liquid_level_sensor_1` ... `liquid_level_sensor_4`, `raw_value_sensor_1` ... `raw_value_sensor_4`, `stem_fault_sensor_1` ... `stem_fault_sensor_4`, `level_empty`, `level_full` and `stem_type`, next to an `identify` button.

> [!NOTE]
> The empty (0%) to full (100%) range is set with the `level_empty` and `level_full` settings (see `Level Calibration`).

## Device Usage

* Connect Device to Zigbee Network: After flashing the software, power on the device to start the connection process. In Zigbee2MQTT, select `Permit Join` to allow the device to connect to the Zigbee network; in Home Assistant, add a new device in the Zigbee Home Automation integration. The built-in LED blinks until the connection completes, then turns off. If you need to reconnect the device, open the controller case and press and hold the `BOOT` button for more than 3 seconds: the LED lights for a second, the device forgets its network and starts searching again (the level calibration and the stem type are kept).

* Stem Placement: Mount the stem so that its lower end stays at least a hand's width (about 10 cm) away from the pump, and so that the float can travel freely without touching the pump, its riser, or the tubing. The pump motor contains magnets that can close the lowest reed switches of the stem and produce a false reading.

* Stem Maintenance: Wipe the stem and the float with a cloth at every refill. Fertilizer water builds up a biofilm that slows the float on the stem and delays the reading.

* Liquid Level: Once the device is connected to the Zigbee network, you can view the liquid level percentage (`liquid_level_sensor_1` ... `liquid_level_sensor_4`) and the sensor raw value in Ω (`raw_value_sensor_1` ... `raw_value_sensor_4`) for each stem. The sensor raw value is the electrical resistance of the stem. It follows the float in steps of 21 mm, so the liquid level percentage changes in steps as well. The device reports a changed liquid level within one second of the float reaching a new step, and repeats the current value every 30 seconds while nothing changes. The sensor raw value is sent together with the liquid level percentage only, so it does not cause any additional updates.

* Level Calibration: In Zigbee2MQTT (or ZHA), set `level_empty` to the sensor raw value (Ω) measured with the liquid at the line that should read 0% (for example, just above the pump), and `level_full` to the sensor raw value (Ω) measured with the liquid at the line that should read 100% (for example, 10 cm below the rim). The two values apply to all four stems. Both values must be between 0 Ω and 300 Ω and at least 10% of the stem's travel apart. A value outside these limits is rejected and the previous value is restored. The values are stored on the device, so they are kept after a power cycle and after reconnecting the device. Use the sensor raw value (`raw_value_sensor_1` ... `raw_value_sensor_4`) to read the stem resistance at both lines. Until they are set, 0% and 100% are the two ends of the stem (240 Ω and 33 Ω for the `KUS SSL-12 Liquid Level Sender`).

* Stem Type: Set `stem_type` to the resistance range of the stems: `American` (240 Ω when empty to 33 Ω when full, the default and the range of the `KUS SSL-12 Liquid Level Sender`) or `European` (0 Ω when empty to 180 Ω or 190 Ω when full). All four stems must be of the same type. Changing the stem type resets `level_empty` and `level_full` to the two ends of the selected range, so repeat the level calibration afterwards.

* Stem Fault: The stem fault (`stem_fault_sensor_1` ... `stem_fault_sensor_4`) turns on when no stem is connected, when the cable is broken, or when the stem resistance is outside the range of the selected stem type. While it is on, the liquid level keeps its last value and the sensor raw value shows the measured resistance (`9999` when nothing is connected). The stem fault follows the stem with a delay of a few seconds. A connector without a stem always reports a stem fault, so disable the entities of unused connectors in Home Assistant.

* Identify: `Identify` from Zigbee2MQTT or Home Assistant blinks the built-in LED for the requested time.

> [!NOTE]
> The device is a Zigbee router: it relays traffic for other devices and should stay plugged in.

> [!NOTE]
> The liquid level is the height of the liquid between the empty and the full line, not its volume. A bucket is wider at the top, so the upper half of the range holds more liquid than the lower half.

<!--- Category: Devices, Tags: Zigbee, Liquid Level --->