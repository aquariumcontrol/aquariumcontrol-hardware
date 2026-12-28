====================
12 V DC Power Supply
====================

The 12 V DC power supply (:need:`HW_COMP__power_supply_12v`) converts the
230 V AC mains supply inside the :doc:`control_cabinet` into a galvanically
isolated, regulated 12 V DC bus powering the control electronics and all
low-voltage actuators.

.. figure:: images/power_supply.png
   :alt: Front panel of the Mean Well NDR-120-12 12 V DC 10 A industrial DIN-rail power supply
   :width: 45%
   :align: center

   Mean Well ``NDR-120-12`` 12 V DC / 10 A DIN-rail power supply showing the
   top DC output terminals (``-V``, ``+V``), front ``+V ADJ`` potentiometer and
   ``DC OK`` indicator LED, and bottom AC mains terminals (PE, ``N``, ``L``).

Selected Part & Supplier Specification
======================================

* **Manufacturer:** MEAN WELL
* **Part Number:** ``NDR-120-12``
* **Key Selection Ratings:** 230 V AC single-phase input (universal
  90–264 V AC), regulated 12 V DC / 10 A (120 W) output, galvanically isolated
  with protective earth bonding, integrated overload / short-circuit /
  over-voltage / over-temperature protection, fanless DIN-rail enclosure
* **Supplier Specification:**
  `MEAN WELL NDR-120 Series Datasheet (PDF) <https://www.meanwell.com/Upload/PDF/NDR-120/NDR-120-SPEC.PDF>`_

Refer to the linked manufacturer datasheet for complete electrical, isolation,
EMC, thermal derating, clearance, and mechanical parameters.

Cabinet Integration
===================

Mounted on the bottom-right DIN rail of the :doc:`control_cabinet`, downstream
of the :doc:`main_switch` and :doc:`circuit_breaker`. Its protective earth
terminal (PE) is bonded to the cabinet protective earth busbar, and its
12 V DC output terminals (``+V`` / ``-V``) supply:

* The CONTROLLINO MEGA relay actuator PLC (:need:`HW_COMP__controllino`) and
  its low-voltage relay supply rail.
* The Raspberry Pi sensor processing board, which converts 12 V DC to the
  5 V DC rail required by :need:`HW_COMP__raspberry_pi`.
* All fused 12 V DC actuator circuits (Balling mineral dosing pumps,
  fresh-water refill pump, and ventilation fans #1 and #2) per
  :need:`HW_REQ__cabinet__internal_power_supply_distribution`.

During cabinet assembly, observe the ventilation clearances stated in the
supplier datasheet to ensure unobstructed free-air convection cooling.

Formal Requirements
===================

The vendor-agnostic component hardware requirements allocated to
:need:`HW_COMP__power_supply_12v` are maintained in
:doc:`requirements/power_supply`:

.. needtable::
   :filter: type == 'hw_req' and 'HW_COMP__power_supply_12v' in satisfied_by
   :columns: id; title; reqtype; safety; derived_from; mitigates
   :style: table
