========================
Main Switch Requirements
========================

Minimal, vendor-agnostic Level-2 component hardware requirements (``hw_req`` /
``HW_REQ__main_switch__*``) allocated to :need:`HW_COMP__main_switch`. For the
selected part, supplier specification link, and cabinet placement, see
:doc:`../main_switch`.

Electrical Isolation & Ratings
==============================

.. hw_req:: Two-Pole AC Load Disconnection
   :id: HW_REQ__main_switch__two_pole_load_disconnection
   :reqtype: Functional
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__main_switch
   :derived_from: SYS_REQ__hardware__mains_isolation_and_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: inspection
   :version: 1

   The main switch shall provide mechanically coupled 2-pole load disconnection
   to simultaneously isolate both live (L) and neutral (N) conductors of the
   single-phase 230 V AC cabinet supply.

.. hw_req:: Rated AC Voltage and Current Capacity
   :id: HW_REQ__main_switch__voltage_and_current_rating
   :reqtype: Operational
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__main_switch
   :derived_from: SYS_REQ__hardware__mains_isolation_and_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: analysis
   :version: 1

   The main switch shall be rated for single-phase AC mains operation at a
   voltage of at least 230 V AC and a continuous operational current of at
   least 16 A.

Mechanical Mounting
===================

.. hw_req:: DIN-Rail Mounting Compatibility
   :id: HW_REQ__main_switch__din_rail_mounting
   :reqtype: Non-Functional
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__main_switch
   :derived_from: SYS_REQ__hardware__enclosure_and_interconnects
   :verification_method: inspection
   :version: 1

   The main switch shall mount on a standard DIN rail inside the control
   cabinet enclosure.
