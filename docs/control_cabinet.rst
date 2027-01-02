.. Migrated from MediaWiki page: Control_cabinet

===============
Control Cabinet
===============

The control cabinet (:need:`HW_COMP__control_cabinet`) houses the power
distribution, protection hardware, main control unit, and relay actuation
assembly for the AquariumControl system.

Included Components
-------------------

* Main control unit (:doc:`raspberry_pi` / :need:`HW_COMP__raspberry_pi`)
* Raspberry Pi interface board (:doc:`raspi_interface_board` / :need:`HW_COMP__raspi_interface_board`)
* Relay actuation unit (:doc:`arduino_relay_actuation` / :need:`HW_COMP__controllino`)
* Power supply 12 V DC (:doc:`power_supply` / :need:`HW_COMP__power_supply_12v`)
* Glass tube fuses (:doc:`glass_tube_fuse` / :need:`HW_COMP__glass_tube_fuse`)
* Circuit breaker (:doc:`circuit_breaker` / :need:`HW_COMP__circuit_breaker`)
* Main switch (:doc:`main_switch` / :need:`HW_COMP__main_switch`)
* External transient overvoltage protection relays for 230 V AC pumps and skimmer
* DIN-rail 230 V AC power sockets (:doc:`power_socket` / :need:`HW_COMP__power_socket`) and DIN rail mount terminals

Assembled Cabinet
-----------------

.. figure:: images/ControlCabinet.png
   :alt: Assembled AquariumControl control cabinet with Raspberry Pi, DIN-rail fuses and sockets, CONTROLLINO MEGA, and 12 V power supply
   :width: 100%

   Assembled AquariumControl control cabinet (top-left: Raspberry Pi with sensor
   board; bottom-left: circuit breaker and fuses; center: DIN-rail 230 V AC
   sockets; right: CONTROLLINO MEGA, external protection relays, and 12 V DC PSU).

Electrical Schematic
--------------------

The wiring diagram below is exported from the editable draw.io source file
``schematics/control_cabinet.drawio`` in ``aquariumcontrol-hardware``.

.. figure:: images/control_cabinet_schematic.svg
   :alt: Electrical wiring schematic of the AquariumControl control cabinet
   :width: 100%

   Electrical schematic of the AquariumControl control cabinet
   (``schematics/control_cabinet.drawio``).

For the multi-folio IEC 60617 QElectroTech wiring diagram
(``schematics/qelectrotech/aquarium_control_cabinet.qet``), complete fuse
designator table (``F1``–``F14``), wire gauges/colors, protection relay
specifications, DIN-rail terminal assignments, and documented engineering
assumptions, see :doc:`wiring_diagram`.

Formal Requirements
-------------------

The formal, atomic Level-2 hardware requirements for the control cabinet are
maintained in :doc:`requirements/control_cabinet`:

.. needtable::
   :filter: type == 'hw_req' and 'HW_COMP__control_cabinet' in satisfied_by
   :columns: id; title; reqtype; safety; derived_from; mitigates
   :style: table

For the step-by-step physical build and commissioning sign-off procedure, see
:doc:`verification`.
