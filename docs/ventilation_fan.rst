===============
Ventilation Fan
===============

The ventilation fans (:need:`HW_COMP__ventilation_fan`) provide active
evaporative cooling for the aquarium water under :need:`FEAT__thermal_control`.
The control system deploys **two** 12 V DC axial fans (ventilation fan #1 and
ventilation fan #2) actuated simultaneously whenever the water temperature
exceeds the configured cooling threshold.

.. figure:: images/ventilation_fan.png
   :alt: 80 x 80 x 25 mm 12 V DC axial ventilation fan used for evaporative aquarium cooling
   :width: 55%
   :align: center

   80 × 80 × 25 mm 12 V DC axial ventilation fan (two units deployed as
   ventilation fans #1 and #2).

Reference Part & Supplier Specification
=======================================

* **Reference Manufacturer / Type:** Sunon 80 × 80 × 25 mm 12 V DC
  sleeve-bearing axial fan (33 dBA)
* **Key Selection Ratings:** 12 V DC nominal supply, 1.8 W nominal power
  consumption per fan (well below the 3 W per-fan limit), 80 × 80 × 25 mm
  axial form factor
* **Quantity Deployed:** 2 units (ventilation fan #1 and ventilation fan #2;
  ~3.6 W combined nominal load, 6 W combined budget limit)
* **Supplier Specification:**
  `Sunon 80×80×25 mm 12 V DC Fan (Neuhold Elektronik) <https://www.neuhold-elektronik.at/dc-luefter/dc-luefter-80x80x25-mm-12v-gleitlager-33-dba-sunon>`_

Refer to the linked supplier specification for complete airflow, acoustic,
bearing, and environmental parameters.

System & Cabinet Integration
============================

Both ventilation fans are external 12 V DC actuators wired to the
:doc:`control_cabinet`:

* Each fan connects to its own dedicated pair of 12 V DC DIN rail mount
  terminals (:need:`HW_REQ__cabinet__dc_rail_terminals`).
* Both fans are switched together by a single 12 V DC relay output on the
  CONTROLLINO MEGA (:need:`HW_COMP__controllino`) powered by the cabinet's
  :doc:`power_supply` (:need:`HW_COMP__power_supply_12v`), while each fan
  retains its own individual overcurrent fuse
  (:need:`HW_REQ__cabinet__per_actuator_fusing`,
  :need:`HW_REQ__cabinet__dc_actuator_switching_path`) so a fault on one fan
  does not disable the second fan.

Formal Requirements
===================

The vendor-agnostic component hardware requirements allocated to
:need:`HW_COMP__ventilation_fan` are maintained in
:doc:`requirements/ventilation_fan`:

.. needtable::
   :filter: type == 'hw_req' and 'HW_COMP__ventilation_fan' in satisfied_by
   :columns: id; title; reqtype; safety; derived_from; mitigates
   :style: table
