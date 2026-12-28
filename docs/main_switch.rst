======================================
Main Switch (2-Pole Load Disconnector)
======================================

The main switch (:need:`HW_COMP__main_switch`) provides manual all-pole
disconnection of the 230 V AC mains supply entering the :doc:`control_cabinet`.

.. note::

   The selected Eaton ``IS-16/2`` (Catalog No. ``276255``) is a **manual main
   load disconnector switch**, not an automatic overcurrent circuit breaker.
   Automatic mains current limitation is provided separately by the downstream
   main circuit breaker (:need:`HW_REQ__cabinet__mains_current_limit`).

Selected Component & Datasheet Specifications
=============================================

* **Manufacturer:** Eaton Industries GmbH
* **Part Number / Catalog No.:** ``IS-16/2`` / ``276255`` (Product range: ``IS``)
* **Function:** 2-pole main load disconnector switch (mechanically coupled
  contacts ``1–2`` and ``3–4``)
* **Standards:** IEC/EN 61439 design verification; EN 45545-2; IEC 61373

.. list-table:: Key Datasheet Parameters (Eaton IS-16/2, 276255)
   :header-rows: 1
   :widths: 44 56

   * - Parameter
     - Value
   * - Number of poles
     - 2-pole (mechanically ganged, terminals ``1–2`` and ``3–4``)
   * - Voltage type & rated voltage
     - AC, 240/415 V AC (minimum rated voltage: 240 V AC)
   * - Rated operational current (:math:`I_n`)
     - 16 A
   * - Rated switching capacity
     - 12.5 kA
   * - Short-circuit withstand capacity (:math:`I_{cw}`)
     - 2 kA
   * - Heat dissipation at :math:`I_n = 16\text{ A}` (IEC/EN 61439)
     - 0.3 W per pole; 0.4 W total equipment (:math:`P_{vid}`), 0 W static (:math:`P_{vs}`)
   * - Operating ambient temperature
     - -5 °C to +40 °C
   * - DIN-rail dimensions
     - 2 modular widths (35 mm W × 80 mm H × 69.5 mm built-in depth; 45 mm front cutout)
   * - Degree of protection
     - IP40
   * - Signal lamp / forced segregation (DIN VDE 0113)
     - None / No

Cabinet Integration
===================

Mounted on the bottom-left DIN rail of the :doc:`control_cabinet` directly at
the 230 V AC mains inlet, upstream of the main circuit breaker and all 230 V AC
and 12 V DC distribution paths. Setting the switch to **OFF** isolates both
live (L) and neutral (N) conductors simultaneously for safe cabinet service
(:need:`HW_REQ__cabinet__all_pole_power_cutoff`).

Formal Requirements
===================

The component-level hardware requirements derived from the Eaton ``IS-16/2``
datasheet are maintained in :doc:`requirements/main_switch`:

.. needtable::
   :filter: type == 'hw_req' and 'HW_COMP__main_switch' in satisfied_by
   :columns: id; title; reqtype; safety; derived_from; mitigates
   :style: table
