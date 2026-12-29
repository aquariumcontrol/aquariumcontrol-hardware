============================
Glass Tube Fuse Requirements
============================

Minimal, vendor-agnostic Level-2 component hardware requirements (``hw_req`` /
``HW_REQ__glass_tube_fuse__*``) allocated to :need:`HW_COMP__glass_tube_fuse`.
For the selected parts, supplier specification links, and cabinet circuit
allocation, see :doc:`../glass_tube_fuse`.

Form Factor & Electrical Characteristic
=======================================

.. hw_req:: 5 mm x 20 mm Glass Tube Form Factor
   :id: HW_REQ__glass_tube_fuse__form_factor
   :reqtype: Non-Functional
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__glass_tube_fuse
   :derived_from: SYS_REQ__hardware__enclosure_and_interconnects
   :verification_method: inspection
   :version: 1

   Each actuator circuit fuse shall be a cylindrical glass tube cartridge fuse
   with a diameter of 5 mm and a length of 20 mm compatible with the control
   cabinet DIN-rail fuse holders.

.. hw_req:: 250 V Rated Voltage and Time-Lag Characteristic
   :id: HW_REQ__glass_tube_fuse__voltage_and_characteristic
   :reqtype: Operational
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__glass_tube_fuse
   :derived_from: SYS_REQ__hardware__mains_isolation_and_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: analysis
   :version: 1

   Each glass tube fuse shall have a rated voltage of at least 250 V AC and a
   time-lag (T) tripping characteristic to tolerate actuator startup inrush
   currents while interrupting sustained overcurrents.

Actuator Circuit Current Ratings
================================

.. hw_req:: 630 mA Fuse Rating for 230 V AC Pumps, Skimmer, Feeder, and Peristaltic Pumps
   :id: HW_REQ__glass_tube_fuse__630ma_circuits
   :reqtype: Operational
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__glass_tube_fuse
   :derived_from: SYS_REQ__hardware__mains_isolation_and_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: inspection
   :version: 1

   The control cabinet shall protect the protein skimmer, 230 V AC main pumps
   #1 and #2, 230 V AC auxiliary pumps #1 and #2, the 230 V AC fish feeder,
   and all 12 V DC Balling peristaltic dosing pumps with individual 630 mA
   time-lag glass tube fuses.

.. hw_req:: 2 A Fuse Rating for Heater and Fresh-Water Refill Pump
   :id: HW_REQ__glass_tube_fuse__2a_circuits
   :reqtype: Operational
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__glass_tube_fuse
   :derived_from: SYS_REQ__hardware__mains_isolation_and_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: inspection
   :version: 1

   The control cabinet shall protect the 230 V AC aquarium heater and the
   12 V DC fresh-water refill pump with individual 2 A time-lag glass tube
   fuses.

.. hw_req:: 200 mA Fuse Rating for Ventilation Fans
   :id: HW_REQ__glass_tube_fuse__200ma_circuits
   :reqtype: Operational
   :safety: electrical
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__glass_tube_fuse
   :derived_from: SYS_REQ__hardware__mains_isolation_and_protection
   :mitigates: HAZ__electrical_fault
   :verification_method: inspection
   :version: 1

   The control cabinet shall protect ventilation fan #1 and ventilation fan #2
   with individual 200 mA time-lag glass tube fuses.
