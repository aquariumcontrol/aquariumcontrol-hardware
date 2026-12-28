===============================
Assembly Verification Checklist
===============================

Formal as-built assembly and commissioning verification checklist for
:need:`HW_COMP__control_cabinet` (``aquariumcontrol-hardware``).

.. important::

   This chapter verifies the **physical assembly and wiring** of a built
   control cabinet against ``schematics/control_cabinet.drawio`` and the formal
   :doc:`Control Cabinet requirements <requirements/control_cabinet>`. It is
   distinct from electrical design verification (schematic/BOM ampacity,
   selectivity, and component rating analysis).

Safety & Execution Order
========================

Execute all four phases strictly in order. **Do not energize the control
cabinet** until Phases 1 and 2 have passed completely.

.. warning::

   The control cabinet contains hazardous **230 V AC mains voltage**. Perform
   Phases 1 and 2 with the cabinet completely unplugged from wall mains and
   verified voltage-free with a two-pole voltage tester. Perform Phases 3 and 4
   with all external 230 V AC and 12 V DC aquarium loads physically
   disconnected and ``aquarium_control`` stopped.

Recording Checklist Results
---------------------------

Completed assembly inspection runs can be recorded as version-linked
verification results for the central :doc:`/release_dashboard/index`:

.. code-block:: bash

   cd aquariumcontrol-doc
   .venv/bin/python scripts/record_test_results.py \
     --repo hardware \
     --manual \
     --environment "Assembled Control Cabinet (Multimeter + aquarium_commissioning)" \
     --runner "manual control cabinet assembly checklist"

Checklist Summary
=================

.. needtable::
   :filter: type == 'test_case' and repo == 'aquariumcontrol-hardware'
   :columns: id; title; result; fully_verifies; partially_verifies
   :style: table

Phase 1: De-Energized Mechanical & Visual Inspection
====================================================

*Precondition: Control cabinet unplugged from 230 V AC wall mains.*

.. test_case:: Verify Enclosure Mounting, Wire Labeling, Cable Routing, and Internal USB Link
   :id: TC__hardware_assembly__enclosure_and_cable_routing
   :repo: aquariumcontrol-hardware
   :test_level: manual
   :framework: manual
   :file: schematics/control_cabinet.drawio
   :result: not_run
   :fully_verifies: HW_REQ__cabinet__cable_routing, HW_REQ__cabinet__rpi_controllino_usb_link
   :tags: hardware_assembly
   :version: 1

   **Precondition:** Cabinet unplugged from wall mains.

   1. Verify all DIN-rail components (Raspberry Pi assembly, CONTROLLINO MEGA,
      12 V DC PSU, main switch, main circuit breaker, fuse holders, protection
      relays, power sockets, and rail mount terminals) are mechanically secured
      and match ``schematics/control_cabinet.drawio``.
   2. Inspect wire terminations and confirm ferrules, wire colors, and labels
      are securely seated with no exposed bare strands outside terminal blocks.
   3. Confirm external power supply, actuator, and sensor cables route cleanly
      out of the cabinet through bottom cable entries with strain relief.
   4. Confirm the internal USB cable is firmly connected between a Raspberry Pi
      USB port and the CONTROLLINO MEGA USB port.

.. test_case:: Verify Inventory of 230 V AC Sockets, Rail Terminals, and Actuator Fuses
   :id: TC__hardware_assembly__terminals_sockets_and_fuses_inventory
   :repo: aquariumcontrol-hardware
   :test_level: manual
   :framework: manual
   :file: schematics/control_cabinet.drawio
   :result: not_run
   :fully_verifies: HW_REQ__cabinet__ac_power_sockets, HW_REQ__cabinet__dc_rail_terminals, HW_REQ__cabinet__tank_level_switch_terminals, HW_REQ__cabinet__feeder_rail_terminals
   :partially_verifies: HW_REQ__cabinet__per_actuator_fusing
   :tags: hardware_assembly
   :version: 1

   **Precondition:** Cabinet unplugged from wall mains.

   1. Confirm 6 dedicated 230 V AC DIN-rail power sockets are installed and
      labeled for: protein skimmer, main pump #1, main pump #2, auxiliary pump
      #1, auxiliary pump #2, and heater.
   2. Confirm dedicated 12 V DC DIN rail mount terminal pairs are installed and
      labeled for: all Balling mineral dosing pumps, fresh-water refill pump,
      ventilation fan #1, and ventilation fan #2.
   3. Confirm a dedicated DIN rail mount terminal pair is installed and labeled
      for the sump tank level switch.
   4. Confirm a dedicated 230 V AC DIN rail mount terminal pair is installed
      and labeled for the fish feeder.
   5. Inspect every actuator fuse holder and confirm a fuse cartridge of the
      specified rating is installed for every actuator circuit, including
      separate fuses for ventilation fans #1 and #2.

Phase 2: De-Energized Continuity, Protective Earth & Wiring Verification
========================================================================

*Precondition: Control cabinet unplugged from 230 V AC wall mains and verified
voltage-free with a two-pole voltage tester.*

.. test_case:: Verify All-Pole Mains Isolation Switch and Main Circuit Breaker Continuity
   :id: TC__hardware_assembly__all_pole_mains_isolation_and_breaker
   :repo: aquariumcontrol-hardware
   :test_level: manual
   :framework: manual
   :file: schematics/control_cabinet.drawio
   :result: not_run
   :partially_verifies: HW_REQ__cabinet__all_pole_power_cutoff, HW_REQ__cabinet__mains_current_limit
   :tags: hardware_assembly
   :version: 1

   **Precondition:** Cabinet unplugged and verified voltage-free.

   1. Set the main switch to **OFF** and measure resistance between the mains
      inlet and the downstream busbars across both live (L) and neutral (N);
      confirm open circuit (infinite resistance) on every conductor.
   2. Set the main switch to **ON** and main circuit breaker to **OFF**; confirm
      open circuit downstream of the breaker.
   3. Set both the main switch and main circuit breaker to **ON**; confirm low
      resistance continuity through the breaker and verify the breaker rating
      marking matches ``schematics/control_cabinet.drawio``.

.. test_case:: Verify Protective Earth Continuity and 230 V AC / 12 V DC Domain Isolation
   :id: TC__hardware_assembly__pe_and_voltage_domain_separation
   :repo: aquariumcontrol-hardware
   :test_level: manual
   :framework: manual
   :file: schematics/control_cabinet.drawio
   :result: not_run
   :partially_verifies: HW_REQ__cabinet__per_actuator_fusing, HW_REQ__cabinet__internal_power_supply_distribution
   :tags: hardware_assembly
   :version: 1

   **Precondition:** Cabinet unplugged and verified voltage-free; all branch
   fuses installed.

   1. Measure continuity from the mains inlet Protective Earth (PE) conductor to
      all DIN rails, the PE contact of all 6 power sockets, and the 12 V DC PSU
      PE terminal; confirm low-resistance bonding (< 1 Ω).
   2. Measure resistance between L and N, between L and PE, and between N and
      PE at the mains inlet (with main switch **ON**); confirm no short circuit.
   3. Measure resistance between the 230 V AC domain (L, N) and the 12 V DC
      domain (+12 V, GND) as well as the tank level switch GPIO terminals;
      confirm complete galvanic separation (open circuit).

.. test_case:: Verify 230 V AC Pump Overvoltage Protection Relay Wiring Paths
   :id: TC__hardware_assembly__ac_pump_protection_relay_wiring
   :repo: aquariumcontrol-hardware
   :test_level: manual
   :framework: manual
   :file: schematics/control_cabinet.drawio
   :result: not_run
   :partially_verifies: HW_REQ__cabinet__pump_overvoltage_protection_relays
   :tags: hardware_assembly
   :version: 1

   **Precondition:** Cabinet unplugged and verified voltage-free.

   1. For each of the 5 inductive 230 V AC pump circuits (protein skimmer, main
      pumps #1 and #2, auxiliary pumps #1 and #2), trace and verify continuity
      from the assigned CONTROLLINO MEGA relay output to the control terminal
      of the corresponding external transient overvoltage protection relay.
   2. Confirm 230 V AC feeds the switched input of each external protection
      relay and verify continuity from each protection relay output through its
      dedicated pump fuse to its dedicated 230 V AC power socket.

.. test_case:: Verify 230 V AC Heater and Fish Feeder Direct Switching Paths
   :id: TC__hardware_assembly__heater_and_feeder_wiring_paths
   :repo: aquariumcontrol-hardware
   :test_level: manual
   :framework: manual
   :file: schematics/control_cabinet.drawio
   :result: not_run
   :partially_verifies: HW_REQ__cabinet__heater_switching_path, HW_REQ__cabinet__feeder_switching_path
   :tags: hardware_assembly
   :version: 1

   **Precondition:** Cabinet unplugged and verified voltage-free.

   1. Verify 230 V AC supply continuity to the CONTROLLINO MEGA relay inputs
      assigned to the heater and the fish feeder.
   2. Verify continuity from the CONTROLLINO MEGA heater relay output through
      the heater fuse to the heater 230 V AC power socket.
   3. Verify continuity from the CONTROLLINO MEGA feeder relay output through
      the feeder fuse to the 230 V AC fish feeder DIN rail mount terminals.

Phase 3: Initial Energization Without External Loads
====================================================

*Precondition: Phases 1 and 2 passed; all external 230 V AC and 12 V DC
actuators physically disconnected; all actuator branch fuses opened/removed so
only the 12 V PSU and controllers are powered.*

.. test_case:: Verify Internal 230 V AC to 12 V DC PSU, Controller Supply Rails, and USB Enumeration
   :id: TC__hardware_assembly__internal_psu_and_controller_rails
   :repo: aquariumcontrol-hardware
   :test_level: manual
   :framework: manual
   :file: schematics/control_cabinet.drawio
   :result: not_run
   :fully_verifies: HW_REQ__cabinet__internal_power_supply_distribution
   :tags: hardware_assembly
   :version: 1

   **Precondition:** External actuators disconnected; actuator branch fuses
   open; cabinet plugged into 230 V AC mains.

   1. Switch the main switch and main circuit breaker to **ON** and confirm the
      12 V DC power supply status LED illuminates with no abnormal noise, odor,
      or breaker trip.
   2. Measure 12.0 V DC (±5%) at the PSU output, the CONTROLLINO MEGA 12 V DC
      supply terminals, and the Raspberry Pi sensor processing board 12 V DC
      input.
   3. Confirm the sensor processing board delivers 5.0 V DC (±5%) to the
      Raspberry Pi and that the Raspberry Pi boots cleanly.
   4. Confirm the CONTROLLINO MEGA powers up, initializes its default relay
      LEDs cleanly, and enumerates on the Raspberry Pi as ``/dev/ttyACM0``.

Phase 4: Functional Actuation & Fuse-Isolation Commissioning
============================================================

*Precondition: Phase 3 passed; ``aquarium_control.service`` stopped; external
230 V AC and 12 V DC loads remain physically disconnected.*

.. test_case:: Verify 12 V DC Actuator Switching, Individual Ventilation Fuses, and Tank Level Input
   :id: TC__hardware_assembly__dc_channels_and_ventilation_fuse_isolation
   :repo: aquariumcontrol-hardware
   :test_level: manual
   :framework: manual
   :file: schematics/control_cabinet.drawio
   :result: not_run
   :partially_verifies: HW_REQ__cabinet__dc_actuator_switching_path, HW_REQ__cabinet__per_actuator_fusing
   :tags: hardware_assembly
   :version: 1

   **Precondition:** 12 V DC actuator branch fuses inserted; external 12 V DC
   loads disconnected; ``aquarium_control`` stopped.

   1. Using ``aquarium_commissioning``, energize each 12 V DC channel one at a
      time (Balling pumps #1–#4, fresh-water refill pump, ventilation) and
      measure 12 V DC at the matching DIN rail terminal pair while verifying
      all other 12 V DC terminals remain at 0 V.
   2. With ventilation energized, open the fuse for ventilation fan #1 and
      verify fan #1's terminal drops to 0 V while fan #2's terminal remains at
      12 V DC; re-insert fan #1's fuse, open fan #2's fuse, and verify the
      converse.
   3. Bridge and open the sump tank level switch DIN rail mount terminal pair
      and verify ``aquarium_commissioning`` reports the expected GPIO state
      transitions.

.. test_case:: Verify 230 V AC Channel Switching, Protection Relay Engagement, and Fuse Isolation
   :id: TC__hardware_assembly__ac_channels_and_fuse_isolation
   :repo: aquariumcontrol-hardware
   :test_level: manual
   :framework: manual
   :file: schematics/control_cabinet.drawio
   :result: not_run
   :partially_verifies: HW_REQ__cabinet__pump_overvoltage_protection_relays, HW_REQ__cabinet__heater_switching_path, HW_REQ__cabinet__feeder_switching_path, HW_REQ__cabinet__per_actuator_fusing
   :tags: hardware_assembly
   :version: 1

   **Precondition:** 230 V AC actuator branch fuses inserted; all 230 V AC
   sockets and fish feeder terminals unloaded; ``aquarium_control`` stopped.

   1. Using ``aquarium_commissioning``, energize each of the 5 inductive pump
      channels (protein skimmer, main pumps #1–#2, auxiliary pumps #1–#2) one at
      a time; verify the corresponding external transient overvoltage
      protection relay engages and 230 V AC appears only at the targeted power
      socket.
   2. Energize the heater channel and confirm 230 V AC appears only at the
      heater socket; energize the feeder channel and confirm 230 V AC appears
      only at the fish feeder DIN rail terminals.
   3. For each 230 V AC circuit while energized, open its individual fuse and
      verify voltage drops to 0 V at that socket/terminal while all other
      energized circuits remain unaffected.
   4. Switch all outputs back to safe defaults and verify all-pole shutdown by
      turning the main switch **OFF** and confirming 0 V across all sockets and
      internal rails.
