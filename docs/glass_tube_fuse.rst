===============
Glass Tube Fuse
===============

The glass tube fuses (:need:`HW_COMP__glass_tube_fuse`) provide individual
per-actuator overcurrent protection inside the :doc:`control_cabinet`
(:need:`HW_REQ__cabinet__per_actuator_fusing`). Three current ratings of
5 mm × 20 mm time-lag (``T``) cartridge fuses are installed across the 230 V AC
and 12 V DC actuator circuits so that each load is protected close to its
operating current while tolerating brief startup inrush transients.

.. figure:: images/glass_tube_fuse.png
   :alt: Cylindrical 5 mm x 20 mm glass tube cartridge fuse with metal end caps
   :width: 55%
   :align: center

   Cylindrical 5 mm × 20 mm time-lag (``T``) glass tube fuse used in the
   control cabinet's individual DIN-rail actuator fuse holders.

Selected Parts & Supplier Specifications
========================================

All actuator circuits share the same cylindrical 5 mm × 20 mm, 250 V AC,
time-lag (``T``) glass tube form factor (ESKA ``522.7xx`` series):

* **630 mA (0.63 A) Time-Lag:** ESKA ``522.715`` (Conrad Art. No.
  ``524333``, pack of 10) —
  `ESKA 522.715 0.63 A 250 V Time-Lag Glass Tube Fuse (Conrad) <https://www.conrad.at/de/p/eska-522-715-522715-feinsicherung-o-x-l-5-mm-x-20-mm-0-63-a-250-v-traege-t-inhalt-10-st-524333.html>`_
* **2 A Time-Lag:** ESKA ``522.720`` (Conrad Art. No. ``523987``, pack
  of 10) —
  `ESKA 522.720 2 A 250 V Time-Lag Glass Tube Fuse (Conrad) <https://www.conrad.at/de/p/eska-522-720-522720-feinsicherung-o-x-l-5-mm-x-20-mm-2-a-250-v-traege-t-inhalt-10-st-523987.html>`_
* **200 mA (0.2 A) Time-Lag:** ESKA ``522.710`` (Conrad Art. No.
  ``524271``, pack of 10) —
  `ESKA 522.710 0.2 A 250 V Time-Lag Glass Tube Fuse (Conrad) <https://www.conrad.at/de/p/eska-522-710-522710-feinsicherung-o-x-l-5-mm-x-20-mm-0-2-a-250-v-traege-t-inhalt-10-st-524271.html>`_

Refer to the linked supplier specifications for complete breaking capacity,
time-current curves, voltage drop, and IEC 60127 compliance parameters.

Actuator Circuit Fuse Allocation
================================

.. list-table::
   :header-rows: 1
   :widths: 34 14 14 18 20

   * - Protected Actuator Circuits
     - Voltage Domain
     - Rated Current
     - Characteristic & Size
     - Reference Part
   * - Protein skimmer, main pumps #1 and #2, auxiliary pumps #1 and #2, fish feeder
     - 230 V AC
     - 630 mA
     - Time-lag (``T``), 5 × 20 mm
     - ESKA ``522.715``
   * - Balling mineral :doc:`peristaltic pumps <peristaltic_pump>`
     - 12 V DC
     - 630 mA
     - Time-lag (``T``), 5 × 20 mm
     - ESKA ``522.715``
   * - Aquarium heater
     - 230 V AC
     - 2 A
     - Time-lag (``T``), 5 × 20 mm
     - ESKA ``522.720``
   * - Fresh-water refill (:doc:`metering pump <metering_pump>`)
     - 12 V DC
     - 2 A
     - Time-lag (``T``), 5 × 20 mm
     - ESKA ``522.720``
   * - :doc:`Ventilation fans <ventilation_fan>` #1 and #2 (separate fuse per fan)
     - 12 V DC
     - 200 mA
     - Time-lag (``T``), 5 × 20 mm
     - ESKA ``522.710``

Cabinet Integration
===================

The glass tube fuses are seated in individual DIN-rail fuse holders mounted on
the bottom-left rail of the :doc:`control_cabinet`, downstream of the
:doc:`circuit_breaker` (:need:`HW_COMP__circuit_breaker`) and each actuator's
switching relay:

* **230 V AC circuits:** Each fuse sits in series between the switched output
  of its external overvoltage protection relay (protein skimmer, main pumps
  #1–#2, auxiliary pumps #1–#2;
  :need:`HW_REQ__cabinet__pump_overvoltage_protection_relays`) or CONTROLLINO
  MEGA relay (heater and fish feeder;
  :need:`HW_REQ__cabinet__heater_switching_path`,
  :need:`HW_REQ__cabinet__feeder_switching_path`) and the corresponding
  :doc:`power_socket` or DIN-rail feeder terminal.
* **12 V DC circuits:** Each fuse sits in series between the CONTROLLINO MEGA
  12 V DC relay output and the actuator's DIN-rail terminal pair
  (:need:`HW_REQ__cabinet__dc_actuator_switching_path`), with ventilation fans
  #1 and #2 sharing one relay output while retaining separate 200 mA fuses.
* **Two-tier selectivity:** Together with the upstream 16 A main circuit
  breaker, the per-circuit glass tube fuses isolate a single faulted actuator
  without tripping the entire control cabinet.

Formal Requirements
===================

The vendor-agnostic component hardware requirements allocated to
:need:`HW_COMP__glass_tube_fuse` are maintained in
:doc:`requirements/glass_tube_fuse`:

.. needtable::
   :filter: type == 'hw_req' and 'HW_COMP__glass_tube_fuse' in satisfied_by
   :columns: id; title; reqtype; safety; derived_from; mitigates
   :style: table
