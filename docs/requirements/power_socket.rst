==================================
230 V AC Power Socket Requirements
==================================

Minimal, vendor-agnostic Level-2 component hardware requirements (``hw_req`` /
``HW_REQ__power_socket__*``) allocated to :need:`HW_COMP__power_socket`. For
the selected part, supplier specification link, and cabinet wiring, see
:doc:`../power_socket`.

Electrical Ratings & Safety Connections
=======================================

.. hw_req:: 250 V AC and 16 A Electrical Rating
   :id: HW_REQ__power_socket__voltage_and_current_rating
   :reqtype: Operational
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__power_socket
   :derived_from: SYS_REQ__hardware__mains_isolation_and_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: analysis
   :version: 1

   Each power socket shall be rated for single-phase AC mains operation up to
   250 V AC and a continuous load current up to 16 A.

.. hw_req:: Three-Conductor Wiring (L1, PE, N)
   :id: HW_REQ__power_socket__three_wire_connection
   :reqtype: Interface
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__power_socket
   :derived_from: SYS_REQ__hardware__mains_isolation_and_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: inspection
   :version: 1

   Each power socket shall provide dedicated terminals connecting all three
   mains conductors: live (L1), protective earth (PE), and neutral (N).

Status Indication & Mechanical Mounting
=======================================

.. hw_req:: Energized State LED Indicator
   :id: HW_REQ__power_socket__energized_status_led
   :reqtype: Functional
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__power_socket
   :derived_from: SYS_REQ__hardware__power_distribution_and_terminals
   :verification_method: test
   :version: 1

   Each power socket shall include an integrated LED indicator that illuminates
   whenever the socket is energized.

.. hw_req:: DIN-Rail Mounting Compatibility
   :id: HW_REQ__power_socket__din_rail_mounting
   :reqtype: Non-Functional
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__power_socket
   :derived_from: SYS_REQ__hardware__enclosure_and_interconnects
   :verification_method: inspection
   :version: 1

   Each power socket shall mount on a standard DIN rail inside the control
   cabinet enclosure.
