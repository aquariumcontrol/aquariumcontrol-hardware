=========================================
Raspberry Pi Interface Board Requirements
=========================================

Level-2 component hardware requirements (``hw_req`` /
``HW_REQ__raspi_interface_board__*``) allocated to
:need:`HW_COMP__raspi_interface_board`. For board photographs, CAD layout,
connector assignments, and cabinet integration, see
:doc:`../raspi_interface_board`.

Power Conversion
================

.. hw_req:: 5 V DC Raspberry Pi Supply from 12 V DC Input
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
   from the control cabinet power supply to a regulated 5 V DC supply voltage
   for the Raspberry Pi.

Sensor Circuits & External Connectors
=====================================

.. hw_req:: DS18B20 Temperature Sensor Connectors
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

   The Raspberry Pi interface board shall provide dedicated connectors for
   attaching DS18B20 1-Wire temperature sensors.

.. hw_req:: Tank Level Sensor Connector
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

   The Raspberry Pi interface board shall provide a dedicated connector for
   attaching the sump tank level sensor.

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
   boards for water temperature, pH, and conductivity measurement and provide
   dedicated micro-BNC connectors for each sensor probe.

Raspberry Pi Interconnect & Mechanical Form Factor
==================================================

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

   The Raspberry Pi interface board shall route all 5 V DC power and sensor
   connections into the standard 40-pin Raspberry Pi GPIO connector.

.. hw_req:: Top-Mounted Raspberry Pi HAT Form Factor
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

   The Raspberry Pi interface board shall seat cleanly on top of the Raspberry
   Pi aligned with the 40-pin GPIO header and mechanical mounting footprint.
