============================
Ventilation Fan Requirements
============================

Minimal, vendor-agnostic Level-2 component hardware requirements (``hw_req`` /
``HW_REQ__ventilation_fan__*``) allocated to :need:`HW_COMP__ventilation_fan`.
For the reference part, supplier specification link, and cabinet wiring, see
:doc:`../ventilation_fan`.

Electrical Supply & Power Limits
================================

.. hw_req:: 12 V DC Supply Voltage Tolerance
   :id: HW_REQ__ventilation_fan__supply_voltage
   :reqtype: Operational
   :safety: livestock
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__ventilation_fan
   :derived_from: SYS_REQ__thermal__ventilation_cooling
   :mitigates: HAZ__overheating
   :verification_method: analysis
   :version: 1

   Each ventilation fan shall operate across a nominal DC supply voltage of
   12 V DC ± 15% (10.2 V DC to 13.8 V DC).

.. hw_req:: Maximum Electrical Power Consumption per Fan
   :id: HW_REQ__ventilation_fan__max_power_consumption
   :reqtype: Operational
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__ventilation_fan
   :derived_from: SYS_REQ__hardware__power_distribution_and_terminals
   :verification_method: analysis
   :version: 1

   Each ventilation fan shall draw a maximum electrical power of 3 W at nominal
   12 V DC supply voltage, limiting the combined electrical load of both
   deployed fans to at most 6 W.

System Deployment Configuration
===============================

.. hw_req:: Dual-Fan Cooling Deployment and Independent Fusing
   :id: HW_REQ__ventilation_fan__dual_fan_configuration
   :reqtype: Functional
   :safety: livestock
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__ventilation_fan
   :derived_from: SYS_REQ__thermal__ventilation_cooling
   :mitigates: HAZ__overheating
   :verification_method: inspection
   :version: 1

   The ventilation subsystem shall deploy two 12 V DC ventilation fans
   (ventilation fan #1 and ventilation fan #2), each wired to its own dedicated
   DIN rail mount terminal pair and individual overcurrent fuse in the control
   cabinet.
