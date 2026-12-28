======================================
Main Switch (2-Pole Load Disconnector)
======================================

The main switch (:need:`HW_COMP__main_switch`) provides manual all-pole
disconnection of the 230 V AC mains supply entering the :doc:`control_cabinet`.

.. note::

   The selected Eaton ``IS-16/2`` (Catalog No. ``276255``) is a **manual main
   load disconnector switch**, not an automatic overcurrent circuit breaker.
   Automatic mains current limitation is provided separately by the downstream
   :doc:`circuit_breaker` (:need:`HW_COMP__circuit_breaker`,
   :need:`HW_REQ__cabinet__mains_current_limit`).

.. figure:: images/Main_switch.png
   :alt: Eaton IS-16/2 (Catalog No. 276255) 2-pole 16 A DIN-rail main load disconnector switch
   :width: 60%
   :align: center

   Eaton ``IS-16/2`` (Catalog No. ``276255``) 2-pole 16 A DIN-rail main load
   disconnector showing the mechanically coupled toggle lever, contact-position
   indicators, and ``1–2`` / ``3–4`` switching schematic.

Selected Part & Supplier Specification
======================================

* **Manufacturer:** Eaton
* **Part Number / Catalog No.:** ``IS-16/2`` / ``276255``
* **Key Selection Ratings:** 2-pole mechanically coupled AC load disconnector,
  240/415 V AC, 16 A, DIN-rail mountable
* **Supplier Specification:**
  `Eaton IS-16/2 (SKU 276255) Product Specification <https://www.eaton.com/us/en-us/skuPage.276255.html>`_

Refer to the linked manufacturer specification for complete electrical,
thermal, mechanical, and compliance parameters.

Cabinet Integration
===================

Mounted on the bottom-left DIN rail of the :doc:`control_cabinet` directly at
the 230 V AC mains inlet, upstream of the main circuit breaker and all 230 V AC
and 12 V DC distribution paths. Setting the switch to **OFF** isolates both
live (L) and neutral (N) conductors simultaneously for safe cabinet service
(:need:`HW_REQ__cabinet__all_pole_power_cutoff`).

Formal Requirements
===================

The vendor-agnostic component hardware requirements allocated to
:need:`HW_COMP__main_switch` are maintained in :doc:`requirements/main_switch`:

.. needtable::
   :filter: type == 'hw_req' and 'HW_COMP__main_switch' in satisfied_by
   :columns: id; title; reqtype; safety; derived_from; mitigates
   :style: table
