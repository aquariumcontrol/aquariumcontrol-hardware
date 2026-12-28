=============
Metering Pump
=============

The fresh-water metering pump (:need:`HW_COMP__metering_pump`) transports
fresh top-off water from the refill reservoir into the aquarium sump under
:need:`FEAT__water_refill`. It is dedicated exclusively to fresh-water
evaporation top-off and is not used for aquarium circulation or chemical
dosing.

.. figure:: images/Metering_Pump.png
   :alt: 12 V DC submersible fresh-water metering pump
   :width: 55%
   :align: center

   12 V DC submersible fresh-water metering pump used to transfer top-off water
   from the refill reservoir into the sump.

Reference Part & Supplier Specification
=======================================

* **Manufacturer / Reference Model:** Tunze Metering Pump ``5000.020``
* **Key Selection Ratings:** 12 V DC low-voltage fresh-water transfer pump
  suited for intermittent top-off operation within the cabinet's 12 V DC power
  and fuse budget (peak ≤ 12 W, continuous < 5 W)
* **Supplier Specification:**
  `Tunze Metering Pump 5000.020 Product Specification <https://tunze.com/Metering-pump/5000.020>`_

Refer to the linked manufacturer specification for complete delivery head,
flow rate, duty-cycle, and mechanical parameters.

System & Cabinet Integration
============================

The metering pump is an external 12 V DC actuator wired to the
:doc:`control_cabinet`:

* Connected to its dedicated pair of 12 V DC DIN rail mount terminals
  (:need:`HW_REQ__cabinet__dc_rail_terminals`).
* Switched via its assigned 12 V DC relay output on the CONTROLLINO MEGA
  (:need:`HW_COMP__controllino`), powered by the cabinet's :doc:`power_supply`
  (:need:`HW_COMP__power_supply_12v`), and protected by an individual
  overcurrent fuse (:need:`HW_REQ__cabinet__per_actuator_fusing`,
  :need:`HW_REQ__cabinet__dc_actuator_switching_path`).

Formal Requirements
===================

The vendor-agnostic component hardware requirements allocated to
:need:`HW_COMP__metering_pump` are maintained in
:doc:`requirements/metering_pump`:

.. needtable::
   :filter: type == 'hw_req' and 'HW_COMP__metering_pump' in satisfied_by
   :columns: id; title; reqtype; safety; derived_from; mitigates
   :style: table
