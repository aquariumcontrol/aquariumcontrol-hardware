========================================
Control Cabinet Wiring Diagram (QET)
========================================

This page documents the multi-folio IEC 60617 electrical wiring diagram for the
:doc:`control_cabinet` (:need:`HW_COMP__control_cabinet`), authored for
`QElectroTech <https://qelectrotech.org/>`_ (tested with QElectroTech
``0.200.1``).

Project Files
=============

All QElectroTech source files live in a dedicated folder inside
``aquariumcontrol-hardware``:

* **Editable QElectroTech Project (4 folios, self-contained):**
  ``schematics/qelectrotech/aquarium_control_cabinet.qet``
* **Reproducible Generator Script:**
  ``schematics/qelectrotech/generate_qet.py``

All required IEC 60617 standard symbols and custom component blocks
(CONTROLLINO MEGA, MEAN WELL ``NDR-120-12``, Raspberry Pi 4B, Raspberry Pi
Interface Board HAT Rev V1, Reltech ``HYDES1D`` DIN-rail sockets, and sensor
probes) are embedded directly inside the project's ``<collection>`` so the
``.qet`` file opens cleanly in QElectroTech without missing library elements.
Master/slave coil-to-contact cross-references (``-K1``–``-K5``) and cross-folio
bus arrows (Folios 1–4) are natively linked.

Folio Overview
==============

Folio 1 — Power Supply & Distribution (230 V AC / 12 V DC)
----------------------------------------------------------

Mains inlet ``X0:1–3``, all-pole main load disconnector ``-Q1`` (Eaton
``IS-16/2``), 16 A B-curve main circuit breaker ``-Q2`` (EFAPEL
``55116 1BP``), cabinet protective-earth busbar ``-PE``, 12 V DC / 10 A SMPS
``-G1`` (MEAN WELL ``NDR-120-12``), folio power bus exports, and wire gauge /
color legend.

.. figure:: images/qet_folio_01_power.png
   :alt: QElectroTech Folio 1 — 230 V AC mains inlet, protection, and 12 V DC power distribution
   :width: 100%

   Folio 1/4: 230 V AC mains inlet, all-pole isolation, 16 A MCB protection,
   and 12 V DC power generation.

Folio 2 — 230 V AC Actuators, Protection Relays (K1–K5) & Fuses (F1–F7)
-----------------------------------------------------------------------

CONTROLLINO MEGA ``-A1`` relay outputs ``R10``–``R14`` (default ``HIGH``)
driving the 12 V DC coils of external transient overvoltage protection relays
``-K1``–``-K5``, whose NO contacts (``11–14``) switch 230 V AC through
individual 630 mA fuses ``-F1``–``-F5`` to DIN-rail sockets ``-XS1``–``-XS5``
(protein skimmer, main pumps #1–#2, auxiliary pumps #1–#2). Direct 230 V AC
relays ``R6`` (fish feeder, 1-minute firmware runtime guard) and ``R7``
(heater) switch through ``-F6`` (630 mA) to ``X2:1–3`` and ``-F7`` (2 A) to
``-XS6``.

.. figure:: images/qet_folio_02_ac_actuators.png
   :alt: QElectroTech Folio 2 — 230 V AC actuators, external protection relays K1-K5, fuses F1-F7, and sockets XS1-XS6
   :width: 100%

   Folio 2/4: 230 V AC actuator switching paths, protection relays ``K1``–``K5``,
   fuses ``F1``–``F7``, power sockets ``XS1``–``XS6``, and feeder terminal
   strip ``X2``.

Folio 3 — 12 V DC Actuators, Fuses (F8–F14) & DIN Terminals (X1:1–14)
---------------------------------------------------------------------

CONTROLLINO MEGA ``-A1`` isolated 12 V DC relays ``R0``–``R5`` (all default
``LOW`` = safe OFF) switching Balling peristaltic pumps #1–#4 (``-M1``–``-M4``)
via ``-F8``–``-F11`` (630 mA), fresh-water refill pump ``-M5`` (1-minute
firmware runtime guard on ``R4``) via ``-F12`` (2 A), and ventilation fans
#1–#2 (``-M6``, ``-M7``) sharing relay ``R5`` through separate 200 mA fuses
``-F13`` and ``-F14``, all terminating on DIN rail terminal strip ``X1:1–14``.

.. figure:: images/qet_folio_03_dc_actuators.png
   :alt: QElectroTech Folio 3 — 12 V DC actuators, fuses F8-F14, and DIN rail terminals X1:1-14
   :width: 100%

   Folio 3/4: 12 V DC actuator switching paths, fuses ``F8``–``F14``, and
   external load terminations ``X1:1–14``.

Folio 4 — Control Electronics, Raspberry Pi HAT Pinout & Sensors
----------------------------------------------------------------

12 V DC power feeds to CONTROLLINO MEGA ``-A1`` and Raspberry Pi Interface
Board HAT Rev V1 ``-A2`` (``J1`` buck converter delivering 5 V / 2.5 A to
Raspberry Pi 4B ``-A3`` via 40-pin header ``J14``), USB serial link
(``/dev/ttyACM0``, 9600 baud), sump tank level float switch ``-B1`` via
``X1:15–16`` and ``J11``, DS18B20 1-Wire probes ``-B2``/``-B3`` (``J12``/``J13``),
and Atlas Scientific OEM water-quality probes ``-B4``–``-B6`` via micro-BNC
connectors ``J8``–``J10``.

.. figure:: images/qet_folio_04_control_sensors.png
   :alt: QElectroTech Folio 4 — Raspberry Pi 4B, Interface Board HAT Rev V1 pinout, Controllino USB link, and sensors
   :width: 100%

   Folio 4/4: Control electronics interconnect, 40-pin HAT pinout, USB link,
   and external aquarium/sump sensors.

Design Assumptions & Missing Data to Confirm On Site
====================================================

Where existing hardware specifications did not fix a physical wiring detail,
explicit engineering assumptions were adopted so the QElectroTech schematic is
complete, internally consistent, and ready to review against the assembled
cabinet. Verify each assumed item below against the physical panel before
issuing the diagram as an as-built revision.

1. Individual Fuse Reference Designators & Ratings (F1–F14)
-----------------------------------------------------------

Fuse ratings, form factor (5 × 20 mm, 250 V AC, time-lag ``T``), and ESKA
``522.7xx`` part numbers are **confirmed** from :doc:`glass_tube_fuse`. The
sequential reference designators ``-F1`` through ``-F14`` and their exact
left-to-right DIN-rail ordering are **assumed** and should be checked against
the physical fuse-holder numbering inside the cabinet.

.. list-table::
   :header-rows: 1
   :widths: 10 26 12 12 18 22

   * - Designator
     - Protected Actuator
     - Domain
     - Rating
     - ESKA Part (Conrad)
     - Upstream Switch -> Load
   * - ``-F1``
     - Protein skimmer
     - 230 V AC
     - 630 mA T
     - ``522.715`` (``524333``)
     - ``-K1`` (``R10``) -> ``-XS1``
   * - ``-F2``
     - Main pump #1
     - 230 V AC
     - 630 mA T
     - ``522.715`` (``524333``)
     - ``-K2`` (``R11``) -> ``-XS2``
   * - ``-F3``
     - Main pump #2
     - 230 V AC
     - 630 mA T
     - ``522.715`` (``524333``)
     - ``-K3`` (``R12``) -> ``-XS3``
   * - ``-F4``
     - Auxiliary pump #1
     - 230 V AC
     - 630 mA T
     - ``522.715`` (``524333``)
     - ``-K4`` (``R13``) -> ``-XS4``
   * - ``-F5``
     - Auxiliary pump #2
     - 230 V AC
     - 630 mA T
     - ``522.715`` (``524333``)
     - ``-K5`` (``R14``) -> ``-XS5``
   * - ``-F6``
     - Fish feeder
     - 230 V AC
     - 630 mA T
     - ``522.715`` (``524333``)
     - ``-A1:R6`` -> ``X2:1–3`` (``-M8``)
   * - ``-F7``
     - Aquarium heater (200 W)
     - 230 V AC
     - 2 A T
     - ``522.720`` (``523987``)
     - ``-A1:R7`` -> ``-XS6``
   * - ``-F8``
     - Balling peristaltic pump #1 (KH)
     - 12 V DC
     - 630 mA T
     - ``522.715`` (``524333``)
     - ``-A1:R0`` -> ``X1:1–2`` (``-M1``)
   * - ``-F9``
     - Balling peristaltic pump #2 (Mg)
     - 12 V DC
     - 630 mA T
     - ``522.715`` (``524333``)
     - ``-A1:R1`` -> ``X1:3–4`` (``-M2``)
   * - ``-F10``
     - Balling peristaltic pump #3 (Ca)
     - 12 V DC
     - 630 mA T
     - ``522.715`` (``524333``)
     - ``-A1:R2`` -> ``X1:5–6`` (``-M3``)
   * - ``-F11``
     - Balling peristaltic pump #4 (spare)
     - 12 V DC
     - 630 mA T
     - ``522.715`` (``524333``)
     - ``-A1:R3`` -> ``X1:7–8`` (``-M4``)
   * - ``-F12``
     - Fresh-water refill pump
     - 12 V DC
     - 2 A T
     - ``522.720`` (``523987``)
     - ``-A1:R4`` -> ``X1:9–10`` (``-M5``)
   * - ``-F13``
     - Ventilation fan #1 (Sunon 80 mm)
     - 12 V DC
     - 200 mA T
     - ``522.710`` (``524271``)
     - ``-A1:R5`` -> ``X1:11–12`` (``-M6``)
   * - ``-F14``
     - Ventilation fan #2 (Sunon 80 mm)
     - 12 V DC
     - 200 mA T
     - ``522.710`` (``524271``)
     - ``-A1:R5`` -> ``X1:13–14`` (``-M7``)

2. Wire Gauges & Wire Color Conventions (Assumed)
-------------------------------------------------

Because cable gauges and insulation colors are not formally specified in the
hardware requirements, the schematic adopts the following standard European
panel wiring conventions (harmonized with IEC 60445 / IEC 60204-1, with
distinct DC colors to avoid visual confusion with 230 V AC blue neutral):

.. list-table::
   :header-rows: 1
   :widths: 28 18 24 30

   * - Circuit Group
     - Assumed Gauge & Type
     - Color Convention (IEC 60757)
     - Notes / On-Site Check
   * - 230 V AC mains inlet (``X0`` -> ``Q1`` -> ``Q2``)
     - ``2.5 mm²`` H07V-K
     - ``L`` = Brown (``BN``), ``N`` = Blue (``BU``), ``PE`` = Green-Yellow (``GNYE``)
     - Rated for 16 A MCB upstream protection with margin.
   * - 230 V AC internal branches (``Q2`` -> ``G1``, ``K1``–``K5``, ``R6/7``, ``F1``–``F7``, ``XS1``–``XS6``, ``X2``)
     - ``1.5 mm²`` H07V-K
     - Unswitched ``L`` = Brown (``BN``), switched ``L'`` = Black (``BK``), ``N`` = Blue (``BU``), ``PE`` = ``GNYE``
     - Verify whether 1.5 mm² is used uniformly downstream of ``Q2`` (if ``Q2`` is 16 A, ensure upstream protection of 1.5 mm² conductors meets local code).
   * - 12 V DC main distribution bus (``G1`` -> ``A1`` Vin, ``A2`` J1, relay commons)
     - ``1.5 mm²`` H07V-K
     - ``+12 V`` = Red (``RD``), ``0 V`` = Black (``BK``)
     - Strict IEC 60204-1 control cabinets alternatively use Dark Blue (``BU``) / Blue-White for DC control; check actual cabinet colors (yellow/black/red visible in :doc:`control_cabinet`).
   * - 12 V DC actuator branches & ``K1``–``K5`` relay coils
     - ``0.75 mm²`` H05V-K
     - ``+12 V`` = Red (``RD``), switched ``+12 V`` = Orange (``OG``), ``0 V`` = Black (``BK``)
     - Rated up to ~6 A (ample margin for 200 mA–2 A fused branches).
   * - 3.3 V sensor / signal harnesses (``J11``–``J13``, ``X1:15–16``)
     - ``0.25–0.5 mm²`` (22–24 AWG)
     - ``1-Wire`` = Green (``GN``), ``I2C`` = Violet (``VT``), ``GPIO`` = Teal (``TQ``), ``+3.3 V`` = ``OG``, ``GND`` = ``BK``
     - Keep physically routed apart from 230 V AC channels to minimize EMI.
   * - Atlas Scientific water probes (``J8``–``J10``)
     - 50 Ω RG-174 coaxial
     - Grey (``GY``) micro-BNC coax
     - Terminated directly at the bottom-edge micro-BNC sockets of ``-A2``.
   * - Host serial link (``-A3`` <-> ``-A1``)
     - Shielded USB 2.0 A-to-B
     - Standard USB cable
     - Enumerated as ``/dev/ttyACM0`` at 9600 baud.

3. External Protection Relays (K1–K5), Coil Voltage & NO/NC Wiring (Assumed)
----------------------------------------------------------------------------

:need:`HW_REQ__cabinet__pump_overvoltage_protection_relays` requires an
external transient overvoltage protection relay on each of the five inductive
230 V AC pump circuits (protein skimmer, main pumps #1–#2, auxiliary pumps
#1–#2), but no exact manufacturer part number or coil voltage is recorded in
the component list.

* **Assumed Part Number:** Slim DIN-rail electromechanical interface relay
  module such as **Finder ``48.52.7.012``** or **Phoenix Contact
  ``PLC-RSC-12DC/21``** (``12 V DC`` coil with integrated freewheeling
  suppression diode and status LED, 1 CO / ``16 A 250 V AC`` contact rated for
  inductive AC loads). *Confirm actual part number mounted on the top-right DIN
  rail above the CONTROLLINO MEGA.*
* **Assumed Coil Voltage — ``12 V DC`` (vs. ``230 V AC``):** Driving
  ``K1``–``K5`` coils at **12 V DC** via CONTROLLINO MEGA ``R10``–``R14``
  keeps inductive coil-switching transients and mains voltage completely off
  those CONTROLLINO MEGA internal relay terminals and takes advantage of the
  relay module's integrated DC flyback diode. *(If the physical relays installed
  in the cabinet instead have 230 V AC coils, ``COM10/11``–``COM14/15`` and the
  coil return bus on Folio 2 must be changed from ``+12 V / 0 V`` to
  ``L1 / N`` with RC snubbers.)*
* **Assumed Contact Wiring — Normally Open (``NO``, terminals ``11–14``):**
  Wiring ``K1``–``K5`` via their **NO contacts (``11–14``)** directly matches
  both:

  1. ``AquariumControllino.ino`` safe defaults documented in
     :doc:`arduino_relay_actuation`: ``R10``–``R14`` initialize to **``HIGH``**
     (energizing ``K1``–``K5`` so all five life-support pumps run automatically
     on power-up, hardware reset, or 3-minute silence-watchdog fallback), while
     ``R0``–``R9`` and ``R15`` initialize to **``LOW``** (heater, feeder,
     refill pump, Balling dosing pumps, and ventilation fans stay safely OFF).
  2. ``aquariumcontrol-core`` ``get_relay_command()`` (``is_inverted = false``
     for all devices, where ``SwitchOn`` sends ``'S'`` / ``HIGH`` and
     ``SwitchOff`` sends ``'U'`` / ``LOW``).

  *(Alternative design note: If pumps must remain powered even during a 12 V DC
  PSU failure, ``K1``–``K5`` can be wired through their NC contacts ``11–12``,
  which requires flipping ``R10``–``R14`` default states to ``LOW`` in firmware
  and inverting pump polarity in software.)*

.. warning::

   **Firmware vs. Configuration Relay-ID Reconciliation Required:**
   The QElectroTech schematic follows ``AquariumControllino.ino`` (``R0``–``R9``
   and ``R15`` default ``LOW``, ``R10``–``R14`` default ``HIGH``, and firmware
   1-minute maximum runtime guards hardcoded on ``R4`` = refill pump and
   ``R6`` = fish feeder). By contrast, ``aquariumcontrol-core/config/aquarium_control.toml``
   currently configures ``heater_id = 2``, ``skimmer_id = 3``,
   ``main_pump1_id = 4``, ``main_pump2_id = 5``, ``aux_pump1_id = 6``,
   ``aux_pump2_id = 7``, ``feeder_id = 8``, ``ventilation_id = 10``,
   ``refill_pump_id = 11``, and ``peristaltic_pump1..4 = 12..15``. Confirm the
   physical wire connections on the CONTROLLINO MEGA and align
   ``aquarium_control.toml`` and ``AquariumControllino.ino`` before final
   commissioning.

4. DIN Rail Terminal Numbering (X0, X1, X2) & Raspberry Pi HAT Pinout
---------------------------------------------------------------------

DIN Rail Terminal Strips (Assumed Numbering)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Terminal strip numbering is assumed and segregated strictly by voltage domain
(mains vs. SELV/low-voltage) with physical end-plates/partitions:

.. list-table::
   :header-rows: 1
   :widths: 14 14 14 26 32

   * - Strip & Pin
     - Signal
     - Domain
     - Connected External Load / Sensor
     - Internal Cabinet Source
   * - ``X0:1``
     - ``L``
     - 230 V AC
     - Mains supply input (live)
     - ``-Q1`` terminal ``1``
   * - ``X0:2``
     - ``N``
     - 230 V AC
     - Mains supply input (neutral)
     - ``-Q1`` terminal ``3``
   * - ``X0:3``
     - ``PE``
     - Earth
     - Mains supply protective earth
     - Cabinet ``-PE`` busbar
   * - ``X1:1`` / ``X1:2``
     - ``+12V_P1`` / ``0V``
     - 12 V DC
     - Balling peristaltic pump #1 (``-M1``)
     - ``-F8`` (630 mA T) / ``0V_DC`` bus
   * - ``X1:3`` / ``X1:4``
     - ``+12V_P2`` / ``0V``
     - 12 V DC
     - Balling peristaltic pump #2 (``-M2``)
     - ``-F9`` (630 mA T) / ``0V_DC`` bus
   * - ``X1:5`` / ``X1:6``
     - ``+12V_P3`` / ``0V``
     - 12 V DC
     - Balling peristaltic pump #3 (``-M3``)
     - ``-F10`` (630 mA T) / ``0V_DC`` bus
   * - ``X1:7`` / ``X1:8``
     - ``+12V_P4`` / ``0V``
     - 12 V DC
     - Balling peristaltic pump #4 (``-M4``)
     - ``-F11`` (630 mA T) / ``0V_DC`` bus
   * - ``X1:9`` / ``X1:10``
     - ``+12V_RF`` / ``0V``
     - 12 V DC
     - Fresh-water refill pump (``-M5``)
     - ``-F12`` (2 A T) / ``0V_DC`` bus
   * - ``X1:11`` / ``X1:12``
     - ``+12V_VF1`` / ``0V``
     - 12 V DC
     - Ventilation fan #1 (``-M6``)
     - ``-F13`` (200 mA T) / ``0V_DC`` bus
   * - ``X1:13`` / ``X1:14``
     - ``+12V_VF2`` / ``0V``
     - 12 V DC
     - Ventilation fan #2 (``-M7``)
     - ``-F14`` (200 mA T) / ``0V_DC`` bus
   * - ``X1:15`` / ``X1:16``
     - ``LVL_IN`` / ``GND``
     - 3.3 V DC
     - Sump tank level float switch (``-B1``)
     - ``-A2`` HAT ``J11`` (``LvlWat`` -> ``GPIO23``)
   * - ``X2:1`` / ``X2:2`` / ``X2:3``
     - ``L_FEED`` / ``N`` / ``PE``
     - 230 V AC
     - Fish feeder (``-M8``)
     - ``-F6`` (630 mA T) / ``N_230V`` / ``PE`` *(segregated from X1)*

Raspberry Pi 4B & Interface Board HAT Rev V1 Pinout
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The pinout on Folio 4 is sourced from the Rev V1 interface board documentation
(:doc:`raspi_interface_board` and :doc:`requirements/raspi_interface_board`):

.. list-table::
   :header-rows: 1
   :widths: 18 18 22 42

   * - 40-Pin Header (``J14``)
     - BCM GPIO / Rail
     - HAT Connector / Circuit
     - Function & On-Board Conditioning
   * - Pins 2, 4
     - ``+5 V DC``
     - ``J1`` (``12V IN``) -> ``U7`` buck
     - Regulated 5 V ±5% (≥ 2.5 A) from 12 V DC via TVS ``D4``, MOSFET ideal diode ``Q1``, buck ``U7``/``L1``, ferrite ``FB1``
   * - Pins 1, 17
     - ``+3.3 V DC``
     - Inner Layer 3 plane
     - Sensor & pull-up supply drawn from Raspberry Pi (budget ≤ 500 mA)
   * - Pins 6, 9, 14, 20, 25, 30, 34, 39
     - ``GND``
     - Inner Layer 2 plane
     - Common digital/sensor ground reference
   * - Pin 3 / Pin 5
     - ``GPIO2`` (SDA) / ``GPIO3`` (SCL)
     - ``J5`` (pH ``0x63``), ``J6`` (Cond ``0x64``), ``J7`` (RTD ``0x66``) -> ``J8``–``J10`` uBNC; ``J15``
     - Shared 3.3 V I2C bus with 4.7 kΩ pull-ups (``R2``/``R3``) and ESD protection
   * - Pin 7
     - ``GPIO4`` (1-Wire)
     - ``J12`` (``TAmb``), ``J13`` (``TWat``) 3-pin JST
     - Shared DS18B20 1-Wire data bus with 4.7 kΩ pull-up (``R1``) and ESD protection
   * - Pin 16
     - ``GPIO23``
     - ``J11`` (``LvlWat``) 2-pin JST -> ``X1:15–16``
     - Sump tank level float switch with 4.7 kΩ pull-up (``R4``) and ``U5`` ESD protection
   * - Pins 11, 13, 15
     - ``GPIO17``, ``GPIO27``, ``GPIO22``
     - ``SW3``, ``SW2``, ``SW1`` (``PB3``–``PB1``)
     - On-board tactile push buttons with 10 kΩ pull-ups to 3.3 V + ESD protection
   * - Pin 12
     - ``GPIO18``
     - ``D2`` (``WS2812B``)
     - On-board addressable RGB status LED powered via ``D1`` (``1N4148``, ~4.4 V)
   * - Spare GPIOs
     - 11 actuator GPIOs, SPI0, UART0
     - ``J3`` (16-pin 2×8), ``J2`` (SPI0), ``J4`` (UART0)
     - ESD-protected expansion headers; unused when CONTROLLINO MEGA handles relay actuation

.. note::

   **Raspberry Pi GPIO Reconciliation Notes (Assumed HAT Rev V1 Priority):**

   * **Tank level switch:** Folio 4 follows the Rev V1 PCB schematic
     (``J11 LvlWat`` -> **BCM ``GPIO23``**, Pin 16). Update
     ``[gpio_handler] tank_level_switch`` in ``aquarium_control.toml``
     (currently defaulted to ``20`` / Pin 38) to ``23`` when running on the
     Rev V1 HAT.
   * **WS2812B RGB status LED:** Folio 4 follows the Rev V1 PCB schematic
     (``D2`` -> **BCM ``GPIO18``**, Pin 12). Note that ``aquarium_control.toml``
     ``[ws2812b]`` currently references ``/dev/spidev0.0`` (``GPIO10``); verify
     driver selection before enabling the status LED in production.
   * **Exact pin-by-pin mapping of spare header ``J3`` (16-pin actuator
     extension):** Not expanded on Folio 4 because relay actuation is offloaded
     to the CONTROLLINO MEGA over USB (``/dev/ttyACM0``).
