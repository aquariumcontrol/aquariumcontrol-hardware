================
Peristaltic Pump
================

The peristaltic pumps (:need:`HW_COMP__peristaltic_pump`) dispense measured
Balling mineral solutions into the aquarium sump under
:need:`FEAT__mineral_dosing`. Unlike the :doc:`metering_pump` used for
fresh-water evaporation top-off, peristaltic pumps provide positive-displacement
low-volume liquid delivery so that dosing quantities are governed directly by
actuation duration and calibrated flow rate.

Reference Part & Supplier Specification
=======================================

* **Reference Model:** 12 V DC miniature peristaltic dosing pump (Amazon ASIN
  ``B07RFR7RHM``)
* **Key Selection Ratings:** 12 V DC nominal operating voltage, 300 mA motor
  current (~3.6 W at 12 V DC), positive-displacement peristaltic pump head
  suitable for Balling mineral solutions
* **Supplier Specification:**
  `12 V DC Peristaltic Dosing Pump (Amazon ASIN B07RFR7RHM) <https://www.amazon.de/-/en/gp/product/B07RFR7RHM/ref=sw_img_1?smid=&th=1>`_

Refer to the linked supplier specification for complete flow rate, tubing
dimensions, and mechanical parameters.

System & Cabinet Integration
============================

Each Balling peristaltic dosing pump is an external 12 V DC actuator wired to
the :doc:`control_cabinet`:

* Connected to its dedicated pair of 12 V DC DIN rail mount terminals
  (:need:`HW_REQ__cabinet__dc_rail_terminals`).
* Switched independently by its assigned 12 V DC relay output on the
  CONTROLLINO MEGA (:need:`HW_COMP__controllino`), powered by the cabinet's
  :doc:`power_supply` (:need:`HW_COMP__power_supply_12v`), and protected by an
  individual overcurrent fuse (:need:`HW_REQ__cabinet__per_actuator_fusing`,
  :need:`HW_REQ__cabinet__dc_actuator_switching_path`).

Formal Requirements
===================

The vendor-agnostic component hardware requirements allocated to
:need:`HW_COMP__peristaltic_pump` are maintained in
:doc:`requirements/peristaltic_pump`:

.. needtable::
   :filter: type == 'hw_req' and 'HW_COMP__peristaltic_pump' in satisfied_by
   :columns: id; title; reqtype; safety; derived_from; mitigates
   :style: table
