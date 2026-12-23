# Liquid Level Sensor Zigbee Device

The Liquid Level Sensor is a Zigbee device that watches the liquid level of up to four containers at once, such as the water buckets of a plant watering system. A float sender, called a stem, hangs through the lid of each container and plugs into a small controller box with a thin cable, and the controller joins your Zigbee network like any other sensor. Once it is paired, Home Assistant or Zigbee2MQTT shows the level of every container as a percentage from empty to full, so an automation can remind you to refill, hold back a watering when a bucket runs low or simply tell you how much is left while you are away.

![Figure 1 (Liquid Level Sensor Zigbee Device)](./Images/Device%20-%202.jpg)

## Description

The device has two kinds of parts, joined by two-wire cables:

* Controller: A Waveshare ESP32-C6-Zero module on a small custom circuit board, housed in a 3D-printed box with four stem connectors side by side on one edge. It runs the Zigbee radio and the firmware, and it is powered through its USB-C port from any 5 V USB adapter that supplies at least 0.5 A. The board measures its own supply voltage along with the stems, so the readings stay steady. The box comes in a desk version and a wall-mount version.
* Stem: A stainless steel float sender of the kind made for the fuel and water tanks of boats, one per container. A float with a magnet slides along a sealed tube and closes the switches inside it one after another, so the electrical resistance between the stem's two wires follows the level. The float is the only moving part, and there are no electronics in the liquid. The stem hangs from the lid on a five-hole flange, and a 12-inch stem reaches almost to the bottom of a 5-gallon bucket.

Everything needed to build the device is in this repository: the [Gerber files](./Gerbers) for the circuit board, the [print files](./Parts) for the box, the [prebuilt firmware](./Binaries), the [Home Assistant and Zigbee2MQTT definitions](./Integrations), and the [assembly diagram and the board polarity guide](./Guides). The files are firmware version 1.0.1 and revision 1.1 of the circuit board. The design sources of the circuit board and the box and the source code of the firmware are not included.

## Features

In your smart home software the Liquid Level Sensor appears as four level sensors with a handful of settings:

* Liquid level: One value per stem, from 0 % at the empty line to 100 % at the full line, in steps of about 2 cm (0.8 in) of liquid. The device reports a changed level within a second and repeats the current value every half minute.
* Raw value: The stem's resistance in ohms, shown next to each level. It is the number you use to calibrate, it shows at a glance whether a stem is connected, and it arrives together with the level, so it adds no traffic of its own.
* Stem fault: An indicator per stem that turns on when a stem is unplugged or its cable is broken. While it is on, the level keeps its last good value instead of dropping to zero.
* Calibration: Two settings, the resistance at the line that should read empty and at the line that should read full, stored on the device. Put the empty line just above the pump and the full line a little below the rim, and the percentage covers exactly the liquid you can use. The calibration applies to all four stems, so use the same stems and containers throughout.
* Stem type: A choice between the two resistance ranges that float senders come in, American and European.

An indicator LED on the controller blinks until the device has joined a Zigbee network, the `Identify` function of Home Assistant and Zigbee2MQTT blinks it again when you need to find the right box, and a button on the module pairs the device with a different network when you move it. The calibration and the stem type survive a power cut and a re-pairing.

## Benefits

* Four containers, one device: A single controller and one USB adapter cover four buckets, tanks or barrels, with one thin cable to each lid instead of a battery sensor, and a battery to change, on every container.
* Refill by need, not by habit: The level of every container is on your dashboard, so you refill before a bucket runs dry and you can tell how many waterings the remaining liquid is good for.
* A reading that stays put: The stem measures with a float, a magnet and fixed resistors. The reading does not depend on the color or the clarity of the liquid and does not wander over time, so the calibration is a one-time job. The stems are sealed stainless steel parts built to live in a tank, and they come in many lengths for deeper containers.
* Local and private: Zigbee needs no Wi-Fi, no cloud account and no app. The device keeps working when the internet is down, and your readings never leave the house.
* Easy to automate: Because the stems show up as ordinary sensors, a threshold, a notification or a refill reminder is one automation away, and Home Assistant keeps the history of every container for graphs. The only additions are a small [converter file](./Integrations/Liquid_Level_Sensor.mjs) for Zigbee2MQTT or a [quirk file](./Integrations/Liquid_Level_Sensor.py) for Home Assistant, both in this repository.
* Good for your network: The device is mains powered and acts as a Zigbee router, relaying traffic for battery-powered sensors nearby and extending the reach of your network.
* Undemanding: The controller is built from a handful of common parts, a small circuit board and two 3D-printed parts, and a phone charger is all the power it needs. The stems are bought ready to use.

## Usage

* Watering reservoirs: Hang a stem in each bucket of a drip watering system. A dashboard shows at a glance how much every group of plants has left, and a notification tells you when a bucket drops below the level you choose.
* Rationed watering: Let the watering automation look at the level before it starts a pump. With plenty of water in the bucket it gives the full amount, when little is left it shortens the runs so the water lasts until the next refill, and it skips a run when the bucket reads empty or a stem fault is reported.
* Vacation care: While you are away, check from your phone that the buckets go down as expected, and let the house tell a neighbor exactly which one needs refilling.
* Fertilizer and nutrient tanks: A stem in the tank of a hydroponic system or of a fertilizer mix shows when it is time to top up.
* Rain barrels and storage tanks: With a longer stem the same controller watches a rain barrel or a storage tank, and tells you whether there is enough for the garden before you plan the watering.

## Getting Started

Order the circuit board with the [Gerber archive](./Gerbers/Liquid_Level_Sensor_Gerbers.zip) and print the box from the [print files](./Parts), solder the module, the small parts and the four connectors onto the board, and fit a cable to each stem. Cut an opening in each lid with a hole saw, drill the five screw holes around it and fasten the stem with the ring that goes under the lid. Flash the [prebuilt firmware](./Binaries) to the ESP32-C6-Zero over USB, plug the controller into a USB adapter and allow new devices to join in Zigbee2MQTT or Home Assistant. Once the indicator LED stops blinking, plug in the stems, read the raw value with the liquid at the empty line and at the full line, copy the two numbers into the calibration settings, and from then on every container reports a percentage you can trust.

The [Liquid Level Sensor Zigbee Device User Manual](./Liquid%20Level%20Sensor.md) has the complete bill of materials with part links, step-by-step assembly instructions with photos, the firmware flashing procedure, the calibration steps and the setup of the Zigbee2MQTT converter and the Home Assistant quirk.

## Support

There are two support options:

* Free support: Use the [issues](https://github.com/ByteZoo-Automations/liquid-level-sensor/issues) of this repository. They are answered on a best-effort basis, with no guaranteed response or resolution time (no SLA).
* Paid support: See [Support Options](https://github.com/ByteZoo-Automations/guides/blob/main/Guides/Support%20Options.md).

## Disclaimer

The Liquid Level Sensor is a do-it-yourself design. The assembled device has not been tested or certified against any safety, radio or other regulatory standard. It is a refill and maintenance aid, not a safety device: a float can stick, a stem or its cable can fail, and while a stem fault is reported the level keeps its last value, so the device can show a level that is no longer true or stop working without notice. It is not a leak, overflow or dry-run protection. Do not rely on its readings alone to protect people, plants, pumps or property, and do not let a reading be the only thing that starts or stops a pump or a valve. The controller is not waterproof and belongs in a dry place. The device is meant for water and plant nutrient solutions and is not built for fuel or other flammable liquids. You build and use it at your own risk, and you are responsible for its safety and for its compliance with the laws that apply to you. The content of this repository is provided "as is", without warranty of any kind, under the [MIT License](./LICENSE.md). The prebuilt firmware contains third-party software under its own licenses, listed in [THIRD-PARTY-NOTICES.md](./THIRD-PARTY-NOTICES.md).

<!--- Category: Devices, Tags: Zigbee, Liquid Level --->