=========================================
Raspberry Pi Interface Board Requirements
=========================================

Level-2 component hardware requirements (``hw_req`` /
``HW_REQ__raspi_interface_board__*``) allocated to
:need:`HW_COMP__raspi_interface_board`. For board photographs, 3D CAD layout,
subsystem details, and cabinet integration, see
:doc:`../raspi_interface_board`.

Power Management & Protection
=============================

.. hw_req:: 5 V DC / 2.5 A Raspberry Pi Supply from 12 V DC Input
   :id: HW_REQ__raspi_interface_board__5v_supply_from_12v
   :reqtype: Functional
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__raspi_interface_board
   :derived_from: SYS_REQ__hardware__power_distribution_and_terminals
   :verification_method: test
   :version: 1

   The Raspberry Pi interface board shall step down the 12 V DC input voltage
   from the control cabinet power supply to a regulated and post-filtered 5 V DC
   (±5%) supply delivering at least 2.5 A to the Raspberry Pi via pins 2 and 4
   of the 40-pin GPIO connector.

.. hw_req:: 12 V Input Reverse-Polarity and TVS/ESD Protection
   :id: HW_REQ__raspi_interface_board__input_protection
   :reqtype: Operational
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__raspi_interface_board
   :derived_from: SYS_REQ__hardware__mains_isolation_and_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: analysis
   :version: 1

   The Raspberry Pi interface board shall protect its 12 V DC power input
   against reverse-polarity connection via an ideal-diode MOSFET circuit and
   against transient overvoltage and electrostatic discharge compliant with
   IEC 61000-4-2.

.. hw_req:: Raspberry Pi 3.3 V Sensor Rail Current Budget
   :id: HW_REQ__raspi_interface_board__3v3_budget
   :reqtype: Operational
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__raspi_interface_board
   :derived_from: SYS_REQ__hardware__power_distribution_and_terminals
   :verification_method: analysis
   :version: 1

   The Raspberry Pi interface board shall draw the 3.3 V DC supply for on-board
   sensor circuits and pull-up networks from the Raspberry Pi 3.3 V regulator
   while keeping total 3.3 V current consumption at or below 500 mA.

.. hw_req:: ESD Protection on External Sensor, Bus, Button, and Extension Lines
   :id: HW_REQ__raspi_interface_board__esd_protection
   :reqtype: Operational
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__raspi_interface_board
   :derived_from: SYS_REQ__hardware__mains_isolation_and_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: inspection
   :version: 1

   The Raspberry Pi interface board shall provide dedicated ESD/TVS protection
   on all external sensor signals, communication buses (I2C, 1-Wire, UART),
   tactile push-button inputs, and actuator extension output lines.

Sensor Circuits & External Connectors
=====================================

.. hw_req:: DS18B20 1-Wire Temperature Sensor Connectors
   :id: HW_REQ__raspi_interface_board__ds18b20_connectors
   :reqtype: Interface
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__raspi_interface_board
   :derived_from: SYS_REQ__sensors__read_aquarium_sensors
   :verification_method: inspection
   :version: 1

   The Raspberry Pi interface board shall provide two dedicated 3-pin
   connectors (ambient and water temperature) supplying 3.3 V DC, GND, and a
   shared 1-Wire data line (GPIO 4) with a 4.7 kΩ pull-up resistor for DS18B20
   temperature probes.

.. hw_req:: Tank Level Sensor Connector with Pull-Up
   :id: HW_REQ__raspi_interface_board__tank_level_connector
   :reqtype: Interface
   :safety: property
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__raspi_interface_board
   :derived_from: SYS_REQ__water__read_level_switch
   :verification_method: inspection
   :version: 1

   The Raspberry Pi interface board shall provide a dedicated 2-pin connector
   for the sump tank level sensor with an on-board 4.7 kΩ pull-up resistor to
   3.3 V DC routed through ESD protection to the Raspberry Pi GPIO input
   (GPIO 23).

.. hw_req:: Embedded Atlas Scientific OEM Circuits with Micro-BNC Connectors
   :id: HW_REQ__raspi_interface_board__atlas_oem_and_micro_bnc
   :reqtype: Interface
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__raspi_interface_board
   :derived_from: SYS_REQ__sensors__read_aquarium_sensors
   :verification_method: inspection
   :version: 1

   The Raspberry Pi interface board shall embed Atlas Scientific OEM circuit
   boards for water temperature, pH, and conductivity measurement on the shared
   3.3 V I2C bus (with 4.7 kΩ pull-up resistors) and provide dedicated
   micro-BNC coaxial connectors for each sensor probe.

User I/O & Extension Interfaces
===============================

.. hw_req:: On-Board Push Buttons and Addressable RGB Status LED
   :id: HW_REQ__raspi_interface_board__user_io
   :reqtype: Functional
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__raspi_interface_board
   :derived_from: SYS_REQ__hardware__enclosure_and_interconnects
   :verification_method: test
   :version: 1

   The Raspberry Pi interface board shall provide three tactile push buttons
   (GPIO 22, GPIO 27, GPIO 17) with 10 kΩ pull-up resistors and an addressable
   WS2812B RGB status LED (GPIO 18) whose 5 V supply is diode-dropped so that
   3.3 V Raspberry Pi logic signals meet the LED input-high threshold.

.. hw_req:: Actuator Extension Header and Bus Expansion Interfaces
   :id: HW_REQ__raspi_interface_board__extension_and_bus_headers
   :reqtype: Interface
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__raspi_interface_board
   :derived_from: SYS_REQ__hardware__enclosure_and_interconnects
   :verification_method: inspection
   :version: 1

   The Raspberry Pi interface board shall provide a 16-pin (2x8) shrouded
   extension header exposing +12 V, +5 V, +3.3 V, GND, and 11 ESD-protected
   GPIO actuator control lines (heater, ventilation fan, four peristaltic
   pumps, two main pumps, two auxiliary pumps, and protein skimmer), together
   with breakout headers for I2C, SPI0, and UART0.

Raspberry Pi Interconnect & PCB Form Factor
===========================================

.. hw_req:: 40-Pin Raspberry Pi GPIO Interconnect
   :id: HW_REQ__raspi_interface_board__40pin_gpio_interconnect
   :reqtype: Interface
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__raspi_interface_board
   :derived_from: SYS_REQ__hardware__enclosure_and_interconnects
   :verification_method: inspection
   :version: 1

   The Raspberry Pi interface board shall route all 5 V DC supply, 3.3 V DC
   sensor rail, ground, sensor bus, user I/O, and extension signals through the
   standard 40-pin Raspberry Pi GPIO connector.

.. hw_req:: 4-Layer PCB and Top-Mounted Raspberry Pi HAT Form Factor
   :id: HW_REQ__raspi_interface_board__hat_mounting_footprint
   :reqtype: Non-Functional
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__raspi_interface_board
   :derived_from: SYS_REQ__hardware__enclosure_and_interconnects
   :verification_method: inspection
   :version: 1

   The Raspberry Pi interface board shall be implemented as a 4-layer printed
   circuit board (top signal layer, dedicated ground plane, 3.3 V power plane,
   and bottom signal/stitched ground layer) that seats cleanly on top of the
   Raspberry Pi aligned with the 40-pin GPIO header and mounting holes.
