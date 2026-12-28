====================
Main Circuit Breaker
====================

The main circuit breaker (:need:`HW_COMP__circuit_breaker`) provides automatic
overcurrent and short-circuit protection for the total 230 V AC mains supply
entering the :doc:`control_cabinet`, limiting the aggregate current drawn by
all cabinet branches (:need:`HW_REQ__cabinet__mains_current_limit`).

.. figure:: images/circuit_breaker.png
   :alt: EFAPEL 55116 1BP 16 A B-characteristic 1-pole plus neutral DIN-rail miniature circuit breaker
   :width: 60%
   :align: center

   EFAPEL ``55116 1BP`` miniature circuit breaker (16 A, B-characteristic,
   1-pole + N, 1 modular unit) protecting the control cabinet mains supply.

Selected Part & Supplier Specification
======================================

* **Manufacturer:** EFAPEL
* **Part Number / Type:** ``55116 1BP`` (16 A, B-characteristic, 1-pole + N,
  1 modular unit)
* **Key Selection Ratings:** 230 V AC single-phase mains protection, 16 A
  rated tripping current, DIN-rail mountable
* **Supplier Specification:**
  `EFAPEL Miniature Circuit Breaker 16 A 1P+N B (OBI) <https://www.obi.at/p/1994227/efapel-leitungsschutzschalter-16-a-1-polig-n-b-1-te>`_

Refer to the linked supplier specification for complete breaking capacity,
tripping characteristic, terminal, and compliance parameters.

Cabinet Integration
===================

Mounted on the bottom-left DIN rail of the :doc:`control_cabinet` directly
downstream of the :doc:`main_switch` (:need:`HW_COMP__main_switch`) and
upstream of all 230 V AC actuator branches and the :doc:`power_supply`
(:need:`HW_COMP__power_supply_12v`). Together with the per-actuator fuses
(:need:`HW_REQ__cabinet__per_actuator_fusing`), it provides two-tier
overcurrent protection for the cabinet wiring and mains inlet.

Formal Requirements
===================

The vendor-agnostic component hardware requirements allocated to
:need:`HW_COMP__circuit_breaker` are maintained in
:doc:`requirements/circuit_breaker`:

.. needtable::
   :filter: type == 'hw_req' and 'HW_COMP__circuit_breaker' in satisfied_by
   :columns: id; title; reqtype; safety; derived_from; mitigates
   :style: table
