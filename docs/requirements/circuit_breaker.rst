=================================
Main Circuit Breaker Requirements
=================================

Minimal, vendor-agnostic Level-2 component hardware requirements (``hw_req`` /
``HW_REQ__circuit_breaker__*``) allocated to :need:`HW_COMP__circuit_breaker`.
For the selected part, supplier specification link, and cabinet placement, see
:doc:`../circuit_breaker`.

Electrical Protection & Ratings
===============================

.. hw_req:: 16 A Automatic Overcurrent and Short-Circuit Protection
   :id: HW_REQ__circuit_breaker__overcurrent_tripping
   :reqtype: Functional
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__circuit_breaker
   :derived_from: SYS_REQ__hardware__mains_isolation_and_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: analysis
   :version: 1

   The main circuit breaker shall automatically interrupt the 230 V AC
   single-phase cabinet mains supply upon overload or short-circuit conditions
   at a rated tripping current of 16 A.

.. hw_req:: Single-Phase 230 V AC Mains Voltage Rating
   :id: HW_REQ__circuit_breaker__ac_mains_rating
   :reqtype: Operational
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__circuit_breaker
   :derived_from: SYS_REQ__hardware__mains_isolation_and_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: analysis
   :version: 1

   The main circuit breaker shall be rated for single-phase AC mains operation
   at a voltage of at least 230 V AC / 50 Hz.

Mechanical Mounting
===================

.. hw_req:: DIN-Rail Mounting Compatibility
   :id: HW_REQ__circuit_breaker__din_rail_mounting
   :reqtype: Non-Functional
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__circuit_breaker
   :derived_from: SYS_REQ__hardware__enclosure_and_interconnects
   :verification_method: inspection
   :version: 1

   The main circuit breaker shall mount on a standard DIN rail inside the
   control cabinet enclosure.
