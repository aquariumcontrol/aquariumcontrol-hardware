===================
Hardware Components
===================

Formal ``hw_comp`` (``HW_COMP__``) registry for physical assemblies, controllers,
sensors, and actuators documented in ``aquariumcontrol-hardware``.

.. hw_comp:: Control Cabinet Assembly
   :id: HW_COMP__control_cabinet
   :repo: aquariumcontrol-hardware
   :category: enclosure
   :status: valid
   :safety: electrical
   :security: NO
   :belongs_to: FEAT__control_cabinet_hardware
   :consists_of: HW_COMP__main_switch, HW_COMP__circuit_breaker, HW_COMP__glass_tube_fuse, HW_COMP__power_supply_12v, HW_COMP__power_socket, HW_COMP__raspberry_pi, HW_COMP__raspi_interface_board, HW_COMP__controllino
   :version: 1

   DIN-rail electrical control cabinet housing the Raspberry Pi, CONTROLLINO MEGA
   PLC, 12 V DC power supply, all-pole main switch, main circuit breaker,
   individual actuator fuses, transient overvoltage protection relays, 230 V AC
   power sockets, and DIN rail mount terminals (:doc:`control_cabinet`).

.. hw_comp:: Main Switch (2-Pole Load Disconnector)
   :id: HW_COMP__main_switch
   :repo: aquariumcontrol-hardware
   :category: power
   :status: valid
   :safety: electrical
   :security: NO
   :belongs_to: FEAT__control_cabinet_hardware, HW_COMP__control_cabinet
   :version: 1

   DIN-rail 2-pole manual load disconnector switch (Eaton ``IS-16/2``, Catalog
   No. ``276255``, 240/415 V AC, 16 A) providing all-pole isolation of the
   control cabinet's 230 V AC mains supply (:doc:`main_switch`).

.. hw_comp:: Main Circuit Breaker
   :id: HW_COMP__circuit_breaker
   :repo: aquariumcontrol-hardware
   :category: power
   :status: valid
   :safety: electrical
   :security: NO
   :belongs_to: FEAT__control_cabinet_hardware, HW_COMP__control_cabinet
   :version: 1

   DIN-rail miniature circuit breaker (EFAPEL ``55116 1BP``, 16 A
   B-characteristic, 1-pole + N) providing automatic overcurrent and
   short-circuit protection for the control cabinet's 230 V AC mains supply
   (:doc:`circuit_breaker`).

.. hw_comp:: Glass Tube Fuse (5 × 20 mm Time-Lag)
   :id: HW_COMP__glass_tube_fuse
   :repo: aquariumcontrol-hardware
   :category: power
   :status: valid
   :safety: electrical
   :security: NO
   :belongs_to: FEAT__control_cabinet_hardware, HW_COMP__control_cabinet
   :version: 1

   Cylindrical 5 mm × 20 mm, 250 V AC time-lag (``T``) glass tube cartridge
   fuses (ESKA ``522.715`` 630 mA, ``522.720`` 2 A, and ``522.710`` 200 mA)
   providing individual per-actuator overcurrent protection inside the control
   cabinet (:doc:`glass_tube_fuse`).

.. hw_comp:: 12 V DC Power Supply
   :id: HW_COMP__power_supply_12v
   :repo: aquariumcontrol-hardware
   :category: power
   :status: valid
   :safety: electrical
   :security: NO
   :belongs_to: FEAT__control_cabinet_hardware, HW_COMP__control_cabinet
   :version: 1

   Industrial DIN-rail switched-mode power supply (Mean Well ``NDR-120-12``,
   90–264 V AC input, 12 V DC / 10 A / 120 W output) supplying galvanically
   isolated 12 V DC power to the control cabinet controllers and low-voltage
   actuators (:doc:`power_supply`).

.. hw_comp:: 230 V AC Power Socket
   :id: HW_COMP__power_socket
   :repo: aquariumcontrol-hardware
   :category: power
   :status: valid
   :safety: electrical
   :security: NO
   :belongs_to: FEAT__control_cabinet_hardware, HW_COMP__control_cabinet
   :version: 1

   DIN-rail-mounted 230 V AC / 16 A control cabinet power socket (six units
   installed; Reltech ``HYDES1D``) with ``L1``/``PE``/``N`` terminals and
   integrated energized status LED (:doc:`power_socket`).

.. hw_comp:: Raspberry Pi Main Control Unit
   :id: HW_COMP__raspberry_pi
   :repo: aquariumcontrol-hardware
   :category: controller
   :status: valid
   :safety: livestock
   :security: YES
   :belongs_to: FEAT__system_infrastructure, HW_COMP__control_cabinet
   :implements: INT__sensors_atlas_i2c, INT__sensors_ds18b20_1wire, INT__sensors_dht_gpio, INT__sensors_tank_level_gpio
   :uses: INT__controllino_serial
   :version: 1

   Single-board computer hosting ``aquarium_control``, MariaDB, Apache/PHP REST
   API, and the static web frontend, providing I2C, 1-Wire, GPIO, SPI, USB
   serial, network, and ``bcm2835_wdt`` hardware watchdog interfaces
   (:doc:`raspberry_pi`).

.. hw_comp:: Raspberry Pi Interface Board
   :id: HW_COMP__raspi_interface_board
   :repo: aquariumcontrol-hardware
   :category: pcb
   :status: valid
   :safety: none
   :security: NO
   :belongs_to: FEAT__control_cabinet_hardware, HW_COMP__control_cabinet
   :implements: INT__sensors_atlas_i2c, INT__sensors_ds18b20_1wire, INT__sensors_tank_level_gpio
   :version: 1

   Custom 4-layer top-mounted Raspberry Pi HAT PCB providing reverse-polarity
   and ESD-protected 12 V DC-to-5 V DC (2.5 A) power conversion, embedded Atlas
   Scientific OEM temperature, pH, and conductivity circuits with micro-BNC
   connectors, DS18B20 and tank level sensor connectors, ESD-protected user I/O
   (three buttons + WS2812B LED), and a 16-pin actuator extension header, all
   routed into the 40-pin GPIO header (:doc:`raspi_interface_board`).

.. hw_comp:: CONTROLLINO MEGA Relay Actuator PLC
   :id: HW_COMP__controllino
   :repo: aquariumcontrol-hardware
   :category: actuator
   :status: valid
   :safety: livestock
   :security: NO
   :belongs_to: FEAT__relay_actuation, HW_COMP__control_cabinet
   :implements: INT__controllino_serial
   :version: 1

   ATmega2560-based industrial DIN-rail PLC providing 16 internal relay outputs
   (``R0``–``R15``) and 24 digital outputs (``D0``–``D23``) over USB serial for
   switching 12 V DC and 230 V AC aquarium loads
   (:doc:`arduino_relay_actuation`).

.. hw_comp:: Sump Water Level Sensor (Float Switch)
   :id: HW_COMP__water_level_sensor
   :repo: aquariumcontrol-hardware
   :category: sensor
   :status: valid
   :safety: property
   :security: NO
   :belongs_to: FEAT__water_refill
   :implements: INT__sensors_tank_level_gpio
   :version: 1

   Two-wire marine-safe mechanical float switch mounted in the aquarium sump
   and wired via cabinet DIN rail terminals to a pull-up Raspberry Pi GPIO
   input (:doc:`water_level_sensor`).

.. hw_comp:: Fresh Water Metering Pump
   :id: HW_COMP__metering_pump
   :repo: aquariumcontrol-hardware
   :category: actuator
   :status: valid
   :safety: property
   :security: NO
   :belongs_to: FEAT__water_refill
   :version: 1

   12 V DC transfer pump transporting fresh top-off water from the refill
   reservoir into the sump when actuated via the control cabinet
   (:doc:`metering_pump`).

.. hw_comp:: Peristaltic Dosing Pump
   :id: HW_COMP__peristaltic_pump
   :repo: aquariumcontrol-hardware
   :category: actuator
   :status: valid
   :safety: livestock
   :security: NO
   :belongs_to: FEAT__mineral_dosing
   :version: 1

   12 V DC positive-displacement peristaltic pump dispensing Balling mineral
   solutions into the sump via individual fused control cabinet channels
   (:doc:`peristaltic_pump`).

.. hw_comp:: Ventilation Fan
   :id: HW_COMP__ventilation_fan
   :repo: aquariumcontrol-hardware
   :category: actuator
   :status: valid
   :safety: livestock
   :security: NO
   :belongs_to: FEAT__thermal_control
   :version: 1

   12 V DC axial cooling fan (two units deployed as ventilation fans #1 and #2)
   actuated via the control cabinet for evaporative cooling of the aquarium
   water (:doc:`ventilation_fan`).

Hardware Component Summary
==========================

.. needtable::
   :types: hw_comp
   :columns: id; title; category; safety; belongs_to
   :style: table
