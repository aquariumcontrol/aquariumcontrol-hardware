========================
Main Switch Requirements
========================

Level-2 component hardware requirements (``hw_req`` / ``HW_REQ__main_switch__*``)
allocated to :need:`HW_COMP__main_switch` (Eaton ``IS-16/2``, Catalog No.
``276255``). For full datasheet specifications and cabinet placement, see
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
   (terminals ``1–2`` and ``3–4``) to simultaneously isolate both live (L) and
   neutral (N) conductors of the single-phase 230 V AC cabinet supply.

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

   The main switch shall be rated for AC operation at a minimum rated voltage
   of 240 V AC (240/415 V AC) and a rated operational current (In) of at least
   16 A.

.. hw_req:: Rated Switching and Short-Circuit Withstand Capacity
   :id: HW_REQ__main_switch__switching_and_short_circuit_capacity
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

   The main switch shall provide a rated switching capacity of at least 12.5 kA
   and a short-circuit withstand capacity (Icw) of at least 2 kA.

Thermal, Environmental & Mechanical Requirements
================================================

.. hw_req:: Operating Ambient Temperature and Heat Dissipation Limits
   :id: HW_REQ__main_switch__thermal_and_ambient_rating
   :reqtype: Non-Functional
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__main_switch
   :derived_from: SYS_REQ__hardware__enclosure_and_interconnects
   :verification_method: analysis
   :version: 1

   The main switch shall support an operating ambient temperature range of
   -5 °C to +40 °C with current-dependent equipment heat dissipation not
   exceeding 0.4 W (0.3 W per pole) at 16 A per IEC/EN 61439 design
   verification.

.. hw_req:: DIN-Rail Modular Form Factor and IP40 Protection
   :id: HW_REQ__main_switch__din_rail_form_factor_and_ip_rating
   :reqtype: Non-Functional
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__main_switch
   :derived_from: SYS_REQ__hardware__enclosure_and_interconnects
   :verification_method: inspection
   :version: 1

   The main switch shall mount on a standard DIN rail within 2 modular widths
   (35 mm width, 80 mm height, 69.5 mm built-in depth) and provide at least IP40
   ingress protection.
