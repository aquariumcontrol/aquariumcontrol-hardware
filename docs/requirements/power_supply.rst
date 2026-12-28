=================================
12 V DC Power Supply Requirements
=================================

Minimal, vendor-agnostic Level-2 component hardware requirements (``hw_req`` /
``HW_REQ__power_supply__*``) allocated to :need:`HW_COMP__power_supply_12v`.
For the selected part, supplier datasheet link, and cabinet placement, see
:doc:`../power_supply`.

Electrical Input & Output Ratings
=================================

.. hw_req:: AC Mains Input and Regulated 12 V DC Output Capacity
   :id: HW_REQ__power_supply__ac_input_and_dc_output
   :reqtype: Functional
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__power_supply_12v
   :derived_from: SYS_REQ__hardware__power_distribution_and_terminals
   :verification_method: test
   :version: 1

   The 12 V DC power supply shall operate from a single-phase 230 V AC / 50 Hz
   mains supply and deliver a regulated 12 V DC output rated for at least 10 A
   (120 W) continuous load.

Electrical Safety & Fault Protections
=====================================

.. hw_req:: Galvanic Isolation, Protective Earth Bonding, and Safety Compliance
   :id: HW_REQ__power_supply__galvanic_isolation_and_safety
   :reqtype: Operational
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__power_supply_12v
   :derived_from: SYS_REQ__hardware__mains_isolation_and_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: analysis
   :version: 1

   The 12 V DC power supply shall provide reinforced galvanic isolation between
   the 230 V AC mains input and the 12 V DC output, a dedicated protective
   earth (PE) connection, and industrial electrical safety compliance
   (such as UL 508 or IEC/EN 62368-1).

.. hw_req:: Built-In Overload, Short-Circuit, Over-Voltage, and Over-Temperature Protection
   :id: HW_REQ__power_supply__fault_protections
   :reqtype: Operational
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__power_supply_12v
   :derived_from: SYS_REQ__hardware__mains_isolation_and_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: analysis
   :version: 1

   The 12 V DC power supply shall integrate overload, short-circuit, output
   over-voltage, and over-temperature protection.

Mechanical & Thermal Integration
================================

.. hw_req:: DIN-Rail Mounting and Passive Convection Cooling
   :id: HW_REQ__power_supply__din_rail_mounting
   :reqtype: Non-Functional
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__power_supply_12v
   :derived_from: SYS_REQ__hardware__enclosure_and_interconnects
   :verification_method: inspection
   :version: 1

   The 12 V DC power supply shall mount on a standard DIN rail inside the
   control cabinet enclosure and cool by passive (fanless) air convection.
