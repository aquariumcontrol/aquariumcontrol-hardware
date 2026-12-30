============================
Raspberry Pi Interface Board
============================

The Raspberry Pi interface board (:need:`HW_COMP__raspi_interface_board`) is a
custom 4-layer HAT-style printed circuit board (Rev V1) mounted directly on top
of the :doc:`raspberry_pi` (:need:`HW_COMP__raspberry_pi`) inside the
:doc:`control_cabinet`. It integrates 12 V DC-to-5 V DC power management with
reverse-polarity and ESD protection, embedded Atlas Scientific OEM
water-quality circuits with micro-BNC probe connectors, DS18B20 temperature and
tank level sensor interfaces, on-board user I/O (three push buttons and a
WS2812B RGB status LED), and an ESD-protected 16-pin actuator extension header,
all routed into the standard 40-pin Raspberry Pi GPIO header.

.. figure:: images/raspi_interface_board_solo.png
   :alt: Top view of the assembled custom Raspberry Pi interface board showing Atlas Scientific OEM circuits, micro-BNC probe connectors, JST sensor connectors, 12 V DC step-down converter, user buttons, RGB LED, extension header, and 40-pin GPIO header
   :width: 55%
   :align: center

   Assembled Raspberry Pi interface board showing the embedded Atlas Scientific
   OEM circuits (conductivity, pH, and RTD temperature), micro-BNC probe
   connectors (``CondWat``, ``PhWat``, ``TWat``), JST connectors (``TAmb``,
   ``TWat``, ``LvlWat``), ``12V IN`` buck converter, tactile buttons, WS2812B
   LED, 16-pin extension header, and 40-pin GPIO header (``J14``).

PCB Architecture & Layout
=========================

The board uses a **4-layer PCB stackup** for clean signal integrity and power
distribution:

1. **Layer 1 (Top):** Component placement and horizontal signal routing
2. **Layer 2 (Inner 1):** Continuous ``GND`` reference plane
3. **Layer 3 (Inner 2):** ``+3.3 V`` sensor power plane
4. **Layer 4 (Bottom):** Vertical signal routing with stitched ``GND`` copper
   pour

.. figure:: images/raspi_interface_board_rendered.png
   :alt: 3D CAD render of the Raspberry Pi interface board showing the 40-pin GPIO header, Atlas Scientific OEM footprints, micro-BNC connectors, JST headers, 16-pin extension header, buttons, LED, and 12 V DC to 5 V DC power stage
   :width: 55%
   :align: center

   3D CAD render of the custom interface board illustrating the HAT mounting
   footprint, bare Atlas Scientific OEM footprints (``J6 Conduct``, ``J5 pH``,
   ``J7 Temp``), micro-BNC probe sockets, JST sensor headers, 16-pin actuator
   extension header, user I/O, and 12 V-to-5 V power stage.

Functional Subsystems & Connectors
==================================

.. list-table::
   :header-rows: 1
   :widths: 22 20 38 20

   * - Subsystem / Silkscreen
     - Connector / Components
     - Function & Electrical Details
     - Related Interface
   * - **Power Management** (``J1`` ``12V IN``)
     - 2-pin screw terminal, TVS diode (``D4``), P-MOSFET ideal diode (``Q1``),
       buck converter (``U7``, ``L1``), ferrite post-filter (``FB1``)
     - Protects 12 V DC input against IEC 61000-4-2 ESD/transients and reverse
       polarity; steps 12 V DC down to regulated, post-filtered **5 V ±5% at up
       to 2.5 A** fed into Raspberry Pi GPIO pins 2 and 4. On-board 3.3 V load
       drawn from Raspberry Pi pins 1 and 17 is bounded to ≤ 500 mA.
     - :need:`HW_REQ__cabinet__internal_power_supply_distribution`
   * - **ESD Protection** (``U4``, ``U5``, ``U6``, ``D7``–``D9``)
     - Three 6-channel ``TPD6F003`` ESD arrays + three discrete ``0603ESDA-09N``
       TVS diodes
     - Protects all 11 actuator extension lines, the tank level input, I2C,
       1-Wire, UART0, and all three user push buttons against electrostatic
       discharge.
     - :need:`HAZ__electrical_fault`
   * - **Atlas Scientific OEM Circuits** (``J6 Conduct``, ``J5 pH``, ``J7 Temp``)
     - Embedded 3.3 V OEM SMD modules + 3 micro-BNC coaxial sockets
       (``J10 CondWat``, ``J9 PhWat``, ``J8 TWat``)
     - Measures water conductivity, pH, and RTD water temperature over the
       shared I2C bus (``GPIO2`` SDA, ``GPIO3`` SCL with 4.7 kΩ pull-ups
       ``R2``/``R3``).
     - :need:`INT__sensors_atlas_i2c`
   * - **DS18B20 Temperature Sensors** (``J12 TAmb``, ``J13 TWat``)
     - Two 3-pin JST connectors (``GND``, ``TSens_1Wire``, ``+3V3``)
     - Connects external DS18B20 1-Wire ambient and water temperature probes on
       ``GPIO4`` with an on-board 4.7 kΩ pull-up resistor (``R1``).
     - :need:`INT__sensors_ds18b20_1wire`
   * - **Tank Level Sensor** (``J11 LvlWat``)
     - 2-pin JST connector (``LvlWater``, ``GND``)
     - Connects the sump float switch (:doc:`water_level_sensor` /
       :need:`HW_COMP__water_level_sensor`) with an on-board 4.7 kΩ pull-up
       (``R4``) routed through ``U5`` ESD protection to ``GPIO23``.
     - :need:`INT__sensors_tank_level_gpio`
   * - **User I/O** (``SW1``–``SW3``, ``D2``)
     - 3 tactile push buttons (``PB1``–``PB3``) + ``WS2812B`` RGB status LED
     - Buttons pulled up via 10 kΩ resistors to ``+3.3 V`` on ``GPIO22``,
       ``GPIO27``, and ``GPIO17``; ``WS2812B`` driven by ``GPIO18`` and powered
       via series diode ``D1`` (``1N4148``, ~4.4 V) so 3.3 V logic-high signals
       remain reliably in specification.
     - :need:`HW_COMP__raspberry_pi`
   * - **Extension & Bus Headers** (``J3``, ``J15``, ``J2``, ``J4``)
     - 16-pin (2×8) shrouded header (``J3``) + I2C (``J15``), SPI0 (``J2``),
       UART0 (``J4``) breakouts
     - Exposes ``+12 V``, ``+5 V``, ``+3.3 V``, ``GND``, and 11 ESD-protected
       actuator GPIOs (``Heater``, ``Fan``, ``PeresPmp1``–``4``,
       ``MainPmp1``–``2``, ``AuxPmp1``–``2``, ``Skimmer``) plus spare bus
       expansion headers.
     - :need:`INT__relay_gpio`
   * - **Raspberry Pi Interconnect** (``J14``)
     - 40-pin Raspberry Pi GPIO header + HAT mounting holes
     - Feeds all 5 V DC power, 3.3 V sensor rail, and I/O signals directly into
       the Raspberry Pi while seating the board neatly on top of the SBC.
     - :need:`HW_COMP__raspberry_pi`

Cabinet & Raspberry Pi Integration
==================================

Mounted directly onto the 40-pin GPIO header of the :doc:`raspberry_pi` on its
top-left DIN-rail carrier inside the :doc:`control_cabinet`:

* Receives 12 V DC from the cabinet :doc:`power_supply` at the ``12V IN`` screw
  terminal and delivers regulated 5 V DC directly through GPIO pins 2 and 4,
  eliminating a separate USB-C power adapter for the Raspberry Pi.
* Terminates the three coaxial water-quality probe cables at its bottom-edge
  micro-BNC connectors and the discrete temperature and level sensor harnesses
  at its top-side JST headers.
* Keeps all sensor signal conditioning, ESD protection, and power conversion
  inside the Raspberry Pi's footprint for clean cabling and compact DIN-rail
  mounting (see the installed cabinet view in :doc:`raspberry_pi`).

Formal Requirements
===================

The formal Level-2 component hardware requirements allocated to
:need:`HW_COMP__raspi_interface_board` are maintained in
:doc:`requirements/raspi_interface_board`:

.. needtable::
   :filter: type == 'hw_req' and 'HW_COMP__raspi_interface_board' in satisfied_by
   :columns: id; title; reqtype; safety; derived_from; mitigates
   :style: table
