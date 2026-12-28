=============================
Peristaltic Pump Requirements
=============================

Minimal, vendor-agnostic Level-2 component hardware requirements (``hw_req`` /
``HW_REQ__peristaltic_pump__*``) allocated to
:need:`HW_COMP__peristaltic_pump`. For the reference part, supplier
specification link, and cabinet wiring, see :doc:`../peristaltic_pump`.

Functional & Electrical Requirements
====================================

.. hw_req:: Positive-Displacement Mineral Dosing Delivery
   :id: HW_REQ__peristaltic_pump__dosing_function
   :reqtype: Functional
   :safety: livestock
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__peristaltic_pump
   :derived_from: SYS_REQ__mineral__calculate_injection_duration
   :verification_method: test
   :version: 1

   Each peristaltic pump shall deliver a repeatable positive-displacement
   liquid volume flow when energized so that mineral dosing quantities are
   determined by actuation duration.

.. hw_req:: 12 V DC Nominal Operating Voltage
   :id: HW_REQ__peristaltic_pump__supply_voltage
   :reqtype: Operational
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__peristaltic_pump
   :derived_from: SYS_REQ__hardware__power_distribution_and_terminals
   :verification_method: analysis
   :version: 1

   Each peristaltic pump shall operate from a nominal 12 V DC supply provided
   by the control cabinet.

.. hw_req:: Maximum Motor Current Consumption
   :id: HW_REQ__peristaltic_pump__motor_current_limit
   :reqtype: Operational
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__peristaltic_pump
   :derived_from: SYS_REQ__hardware__power_distribution_and_terminals
   :verification_method: analysis
   :version: 1

   Each peristaltic pump shall draw a motor current not exceeding 300 mA at
   nominal 12 V DC operating voltage.
