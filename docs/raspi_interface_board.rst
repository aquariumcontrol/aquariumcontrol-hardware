============================
Raspberry Pi Interface Board
============================

The Raspberry Pi interface board (:need:`HW_COMP__raspi_interface_board`) is a
custom HAT-style printed circuit board mounted directly on top of the
:doc:`raspberry_pi` (:need:`HW_COMP__raspberry_pi`) inside the
:doc:`control_cabinet`. It consolidates the 12 V DC-to-5 V DC controller power
conversion, embedded Atlas Scientific OEM water-quality measurement circuits,
DS18B20 temperature sensor connectors, and the sump tank level sensor connector
onto the standard 40-pin Raspberry Pi GPIO header.

.. figure:: images/raspi_interface_board_solo.png
   :alt: Top view of the assembled custom Raspberry Pi interface board showing Atlas Scientific OEM circuits, micro-BNC probe connectors, JST sensor connectors, 12 V DC step-down converter, and 40-pin GPIO header
   :width: 55%
   :align: center

   Assembled Raspberry Pi interface board showing the embedded Atlas Scientific
   OEM circuits (conductivity, pH, and RTD temperature), micro-BNC probe
   connectors (``CondWat``, ``PhWat``, ``TWat``), JST connectors (``TAmb``,
   ``TWat``, ``LvlWat``), ``12V IN`` buck converter, and 40-pin GPIO header
   (``J14``).

PCB Layout & Embedded Circuits
==============================

.. figure:: images/raspi_interface_board_rendered.png
   :alt: 3D CAD render of the Raspberry Pi interface board showing the 40-pin GPIO header, Atlas Scientific OEM footprints, micro-BNC connectors, JST headers, and 12 V DC to 5 V DC power stage
   :width: 55%
   :align: center

   3D CAD render of the custom interface board illustrating the HAT mounting
   footprint, bare Atlas Scientific OEM footprints (``J6 Conduct``, ``J5 pH``,
   ``J7 Temp``), micro-BNC sockets, JST sensor headers, and 12 V-to-5 V power
   stage.

On-Board Subsystems & Connectors
================================

.. list-table::
   :header-rows: 1
   :widths: 22 20 36 22

   * - Subsystem / Silkscreen
     - Connector / Form
     - Function
     - Related Interface
   * - **12 V DC → 5 V DC Power Stage** (``12V IN``)
     - 2-pin screw terminal + on-board buck regulator
     - Steps down 12 V DC from the :doc:`power_supply`
       (:need:`HW_COMP__power_supply_12v`) to regulated 5 V DC feeding the
       Raspberry Pi via the 40-pin header
     - :need:`HW_REQ__cabinet__internal_power_supply_distribution`
   * - **Atlas Scientific OEM Circuits** (``J6 Conduct``, ``J5 pH``, ``J7 Temp``)
     - Embedded OEM SMD modules + 3 micro-BNC connectors (``CondWat``,
       ``PhWat``, ``TWat``)
     - Measures water conductivity, pH, and RTD water temperature and connects
       all three OEM modules to the Raspberry Pi I2C bus
     - :need:`INT__sensors_atlas_i2c`
   * - **DS18B20 Temperature Sensors** (``J12 TAmb``, ``J13 TWat``)
     - Dedicated JST connectors
     - Connects external DS18B20 1-Wire ambient and water temperature probes
     - :need:`INT__sensors_ds18b20_1wire`
   * - **Tank Level Sensor** (``J11 LvlWat``)
     - Dedicated JST connector
     - Connects the sump float switch (:doc:`water_level_sensor` /
       :need:`HW_COMP__water_level_sensor`) routed from the cabinet DIN-rail
       terminals
     - :need:`INT__sensors_tank_level_gpio`
   * - **Raspberry Pi Interconnect** (``J14``)
     - 40-pin Raspberry Pi GPIO header + HAT mounting holes
     - Feeds all 5 V DC power and sensor I/O signals directly into the
       Raspberry Pi while seating the board neatly on top of the SBC
     - :need:`HW_COMP__raspberry_pi`

Cabinet & Raspberry Pi Integration
==================================

Mounted directly onto the 40-pin GPIO header of the :doc:`raspberry_pi` on its
top-left DIN-rail carrier inside the :doc:`control_cabinet`:

* Receives 12 V DC from the cabinet :doc:`power_supply` at the ``12V IN`` screw
  terminal and delivers regulated 5 V DC directly through the 40-pin header,
  eliminating a separate USB-C power adapter for the Raspberry Pi.
* Terminates the three coaxial water-quality probe cables at its bottom-edge
  micro-BNC connectors and the discrete temperature and level sensor harnesses
  at its top-side JST headers.
* Keeps all sensor signal conditioning inside the Raspberry Pi's footprint for
  clean cabling and compact DIN-rail mounting (see the installed cabinet view
  in :doc:`raspberry_pi`).

Formal Requirements
===================

The formal Level-2 component hardware requirements allocated to
:need:`HW_COMP__raspi_interface_board` are maintained in
:doc:`requirements/raspi_interface_board`:

.. needtable::
   :filter: type == 'hw_req' and 'HW_COMP__raspi_interface_board' in satisfied_by
   :columns: id; title; reqtype; safety; derived_from; mitigates
   :style: table
