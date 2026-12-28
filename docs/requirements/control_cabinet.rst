============================
Control Cabinet Requirements
============================

Atomic Level-2 hardware requirements (``hw_req`` / ``HW_REQ__cabinet__*``)
allocated to :need:`HW_COMP__control_cabinet`. For physical layout, assembled
photographs, and the draw.io electrical schematic, see
:doc:`../control_cabinet`.

Electrical Isolation & Overcurrent Protection
=============================================

.. hw_req:: All-Pole Mains Power Isolation
   :id: HW_REQ__cabinet__all_pole_power_cutoff
   :reqtype: Operational
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__control_cabinet
   :derived_from: SYS_REQ__hardware__mains_isolation_and_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: inspection
   :version: 1

   The control cabinet shall provide a main switch capable of disconnecting all
   conductors of the 230 V AC mains power supply.

.. hw_req:: Mains Supply Current Limitation
   :id: HW_REQ__cabinet__mains_current_limit
   :reqtype: Operational
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__control_cabinet
   :derived_from: SYS_REQ__hardware__mains_isolation_and_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: inspection
   :version: 1

   The control cabinet shall limit the total current drawn from the 230 V AC
   mains power supply via a main circuit breaker.

.. hw_req:: Individual Actuator Overcurrent Protection
   :id: HW_REQ__cabinet__per_actuator_fusing
   :reqtype: Operational
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__control_cabinet
   :derived_from: SYS_REQ__hardware__mains_isolation_and_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: inspection
   :version: 1

   The control cabinet shall provide individual overcurrent fuse protection for
   each actuator circuit: protein skimmer, main pumps #1 and #2, auxiliary
   pumps #1 and #2, fish feeder, heater, Balling mineral dosing pumps,
   fresh-water refill pump, and ventilation fans #1 and #2.

Power Distribution, Sockets & Terminals
=======================================

.. hw_req:: 230 V AC Power Sockets for Mains Loads
   :id: HW_REQ__cabinet__ac_power_sockets
   :reqtype: Interface
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__control_cabinet
   :derived_from: SYS_REQ__hardware__power_distribution_and_terminals
   :verification_method: inspection
   :version: 1

   The control cabinet shall provide dedicated 230 V AC power sockets for the
   protein skimmer, main pump #1, main pump #2, auxiliary pump #1, auxiliary
   pump #2, and heater.

.. hw_req:: 12 V DC Rail Mount Terminals for Low-Voltage Actuators
   :id: HW_REQ__cabinet__dc_rail_terminals
   :reqtype: Interface
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__control_cabinet
   :derived_from: SYS_REQ__hardware__power_distribution_and_terminals
   :verification_method: inspection
   :version: 1

   The control cabinet shall provide a dedicated pair of DIN rail mount
   terminals for each 12 V DC actuator: all Balling mineral dosing pumps, the
   fresh-water refill pump, ventilation fan #1, and ventilation fan #2.

.. hw_req:: Tank Level Switch Rail Mount Terminals
   :id: HW_REQ__cabinet__tank_level_switch_terminals
   :reqtype: Interface
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__control_cabinet
   :derived_from: SYS_REQ__hardware__power_distribution_and_terminals
   :verification_method: inspection
   :version: 1

   The control cabinet shall provide a dedicated pair of DIN rail mount
   terminals for connecting the sump tank level switch.

.. hw_req:: 230 V AC Rail Mount Terminals for Fish Feeder
   :id: HW_REQ__cabinet__feeder_rail_terminals
   :reqtype: Interface
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__control_cabinet
   :derived_from: SYS_REQ__hardware__power_distribution_and_terminals
   :verification_method: inspection
   :version: 1

   The control cabinet shall provide a dedicated pair of 230 V AC DIN rail
   mount terminals for connecting the fish feeder.

.. hw_req:: Internal 230 V AC to 12 V DC and Controller Power Supply
   :id: HW_REQ__cabinet__internal_power_supply_distribution
   :reqtype: Functional
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__control_cabinet
   :derived_from: SYS_REQ__hardware__power_distribution_and_terminals
   :verification_method: inspection
   :version: 1

   The control cabinet shall supply 230 V AC to the internal 12 V DC power
   supply unit and distribute 12 V DC power from that unit to both the
   CONTROLLINO MEGA relay actuator and the Raspberry Pi sensor processing board
   (which transforms 12 V DC to the 5 V DC required by the Raspberry Pi).

Actuator Switching Paths & Transient Protection
===============================================

.. hw_req:: Fused 12 V DC Relay-to-Terminal Wiring Path
   :id: HW_REQ__cabinet__dc_actuator_switching_path
   :reqtype: Functional
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__control_cabinet
   :derived_from: SYS_REQ__hardware__mains_isolation_and_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: inspection
   :version: 1

   The control cabinet shall supply 12 V DC to the low-voltage relay inputs of
   the CONTROLLINO MEGA and route each relay output through its actuator fuse
   to the corresponding DIN rail mount terminal; ventilation fans #1 and #2
   shall share one relay output while retaining distinct fuses.

.. hw_req:: Fused 230 V AC Heater Switching Path
   :id: HW_REQ__cabinet__heater_switching_path
   :reqtype: Functional
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__control_cabinet
   :derived_from: SYS_REQ__hardware__mains_isolation_and_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: inspection
   :version: 1

   The control cabinet shall supply 230 V AC to the heater relay input of the
   CONTROLLINO MEGA and route the relay output through the heater fuse to the
   heater power socket.

.. hw_req:: Fused 230 V AC Feeder Switching Path
   :id: HW_REQ__cabinet__feeder_switching_path
   :reqtype: Functional
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__control_cabinet
   :derived_from: SYS_REQ__hardware__mains_isolation_and_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: inspection
   :version: 1

   The control cabinet shall supply 230 V AC to the feeder relay input of the
   CONTROLLINO MEGA and route the relay output through the feeder fuse to the
   fish feeder DIN rail mount terminals.

.. hw_req:: Transient Overvoltage Protection Relays for 230 V AC Pumps
   :id: HW_REQ__cabinet__pump_overvoltage_protection_relays
   :reqtype: Operational
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__control_cabinet
   :derived_from: SYS_REQ__hardware__transient_overvoltage_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: inspection
   :version: 1

   The control cabinet shall interpose an external transient overvoltage
   protection relay for each 230 V AC inductive pump load (protein skimmer,
   main pumps #1 and #2, auxiliary pumps #1 and #2), driving each protection
   relay control terminal from its assigned CONTROLLINO MEGA relay output and
   routing its 230 V AC switched output through the pump's individual fuse to
   its dedicated power socket.

Internal Interconnects & Cable Routing
======================================

.. hw_req:: Internal Raspberry Pi to Controllino USB Connection
   :id: HW_REQ__cabinet__rpi_controllino_usb_link
   :reqtype: Interface
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__control_cabinet
   :derived_from: SYS_REQ__hardware__enclosure_and_interconnects
   :verification_method: inspection
   :version: 1

   The control cabinet shall connect one USB port of the Raspberry Pi to the
   USB serial port of the CONTROLLINO MEGA.

.. hw_req:: External Cable Entry and Bottom Routing
   :id: HW_REQ__cabinet__cable_routing
   :reqtype: Non-Functional
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__control_cabinet
   :derived_from: SYS_REQ__hardware__enclosure_and_interconnects
   :verification_method: inspection
   :version: 1

   The control cabinet enclosure shall allow routing all external power supply,
   actuator, and sensor cables out of the cabinet, preferably through cable
   entries at the bottom of the cabinet.
