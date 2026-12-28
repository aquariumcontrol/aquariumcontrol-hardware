==========================
Metering Pump Requirements
==========================

Minimal, vendor-agnostic Level-2 component hardware requirements (``hw_req`` /
``HW_REQ__metering_pump__*``) allocated to :need:`HW_COMP__metering_pump`.
For the reference part, supplier specification link, and cabinet wiring, see
:doc:`../metering_pump`.

Functional & Electrical Requirements
====================================

.. hw_req:: Fresh-Water Top-Off Transfer Function
   :id: HW_REQ__metering_pump__water_transfer_function
   :reqtype: Functional
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__metering_pump
   :derived_from: SYS_REQ__water__actuate_refill_pump
   :verification_method: test
   :version: 1

   The metering pump shall transport fresh top-off water from the refill
   reservoir into the aquarium sump whenever energized via its dedicated
   control cabinet channel.

.. hw_req:: 12 V DC Nominal Supply Voltage
   :id: HW_REQ__metering_pump__supply_voltage
   :reqtype: Operational
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__metering_pump
   :derived_from: SYS_REQ__hardware__power_distribution_and_terminals
   :verification_method: analysis
   :version: 1

   The metering pump shall operate from a nominal 12 V DC supply provided by
   the control cabinet.

.. hw_req:: Peak and Continuous Electrical Power Limits
   :id: HW_REQ__metering_pump__power_consumption_limits
   :reqtype: Operational
   :safety: none
   :security: NO
   :status: valid
   :repo: aquariumcontrol-hardware
   :satisfied_by: HW_COMP__metering_pump
   :derived_from: SYS_REQ__hardware__power_distribution_and_terminals
   :verification_method: analysis
   :version: 1

   The metering pump shall draw a peak electrical power not exceeding 12 W and
   a continuous operating power consumption below 5 W at 12 V DC.
