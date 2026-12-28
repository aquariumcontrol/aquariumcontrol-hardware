=====================
230 V AC Power Socket
=====================

The 230 V AC power sockets (:need:`HW_COMP__power_socket`) provide dedicated,
individually fused mains outlets mounted inside the :doc:`control_cabinet` for
the six switched 230 V AC aquarium loads (protein skimmer, main pumps #1 and
#2, auxiliary pumps #1 and #2, and heater; see
:need:`HW_REQ__cabinet__ac_power_sockets`).

.. figure:: images/power_socket.png
   :alt: DIN-rail 230 V AC control cabinet power socket with green energized indicator LED and L1, PE, N terminals
   :width: 45%
   :align: center

   DIN-rail 230 V AC power socket showing the green energized status LED,
   protective-earth contacts, and bottom ``L1``, ``PE``, and ``N`` screw
   terminals.

Selected Part & Supplier Specification
======================================

* **Manufacturer / Reference Model:** Reltech ``HYDES1D`` (grey DIN-rail
  control cabinet power socket with status LED, Pollin Art. No. ``553772``)
* **Key Selection Ratings:** Rated up to 250 V AC / 16 A, three-conductor
  screw terminals (``L1``, ``PE``, ``N``), integrated energized status LED,
  DIN-rail mountable
* **Quantity Installed:** 6 units (protein skimmer, main pump #1, main
  pump #2, auxiliary pump #1, auxiliary pump #2, and heater)
* **Supplier Specification:**
  `Reltech HYDES1D DIN-Rail Control Cabinet Power Socket (Pollin) <https://www.pollin.at/p/reltech-steckdose-fuer-schaltschrank-hydes1d-grau-553772>`_

Refer to the linked supplier specification for complete dimensions, terminal
wire gauge, and compliance parameters.

Cabinet Integration
===================

Mounted on the center DIN rail of the :doc:`control_cabinet`
(:need:`HW_REQ__cabinet__ac_power_sockets`):

* Each socket's live (``L1``) terminal is wired through its individual actuator
  overcurrent fuse (:need:`HW_REQ__cabinet__per_actuator_fusing`) from either
  its external transient overvoltage protection relay (protein skimmer, main
  pumps #1–#2, auxiliary pumps #1–#2;
  :need:`HW_REQ__cabinet__pump_overvoltage_protection_relays`) or the
  CONTROLLINO MEGA heater relay output
  (:need:`HW_REQ__cabinet__heater_switching_path`).
* Each socket's protective earth (``PE``) terminal is bonded to the cabinet PE
  busbar and neutral (``N``) connects to the switched neutral bus downstream of
  the :doc:`main_switch` and :doc:`circuit_breaker`.
* The integrated LED illuminates whenever the respective 230 V AC actuator
  channel is energized, providing immediate visual feedback during operation
  and commissioning.

Formal Requirements
===================

The vendor-agnostic component hardware requirements allocated to
:need:`HW_COMP__power_socket` are maintained in
:doc:`requirements/power_socket`:

.. needtable::
   :filter: type == 'hw_req' and 'HW_COMP__power_socket' in satisfied_by
   :columns: id; title; reqtype; safety; derived_from; mitigates
   :style: table
