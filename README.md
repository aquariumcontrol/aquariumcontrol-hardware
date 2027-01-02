# aquariumcontrol-hardware

Physical hardware documentation, electrical schematics, and component assets for
the **AquariumControl** saltwater aquarium automation system.

## Repository Layout

```text
aquariumcontrol-hardware/
├── schematics/
│   ├── control_cabinet.drawio          # Editable draw.io electrical schematic source
│   └── qelectrotech/
│       ├── aquarium_control_cabinet.qet  # Editable 4-folio QElectroTech (0.200.1) wiring diagram
│       └── generate_qet.py               # Reproducible Python generator for the QET project
└── docs/                               # Pure Sphinx-Needs RST docs (synced by aquariumcontrol-doc)
    ├── index.rst                       # Hardware Documentation overview
    ├── components.rst                  # Formal HW_COMP__* hardware component registry
    ├── control_cabinet.rst             # Control cabinet layout, photo, schematic & requirements table
    ├── wiring_diagram.rst              # QElectroTech 4-folio wiring diagram, assumptions & pinout tables
    ├── main_switch.rst                 # Main 2-pole load disconnector switch (Eaton IS-16/2)
    ├── circuit_breaker.rst             # Main 16 A miniature circuit breaker (EFAPEL 55116 1BP)
    ├── glass_tube_fuse.rst             # 5x20 mm time-lag glass tube fuses (ESKA 522.710/715/720)
    ├── power_supply.rst                # 12 V DC industrial DIN-rail power supply (Mean Well NDR-120-12)
    ├── power_socket.rst                # 230 V AC DIN-rail power socket with status LED (Reltech HYDES1D)
    ├── raspberry_pi.rst                # Main control unit, hardware interfaces & watchdog
    ├── raspi_interface_board.rst       # Custom Raspberry Pi sensor & power interface HAT board
    ├── arduino_relay_actuation.rst     # CONTROLLINO MEGA relay actuator hardware & wiring
    ├── water_level_sensor.rst          # Sump float switch hardware & electrical interface
    ├── metering_pump.rst               # Fresh-water / dosing metering pump hardware
    ├── peristaltic_pump.rst            # 12 V DC Balling mineral peristaltic dosing pump hardware
    ├── ventilation_fan.rst             # 12 V DC axial ventilation fan hardware (2 units)
    ├── requirements/
    │   ├── index.rst                   # Hardware Requirements index
    │   ├── control_cabinet.rst         # Formal atomic HW_REQ__cabinet__* requirements
    │   ├── main_switch.rst             # Formal HW_REQ__main_switch__* requirements
    │   ├── circuit_breaker.rst         # Formal HW_REQ__circuit_breaker__* requirements
    │   ├── glass_tube_fuse.rst         # Formal HW_REQ__glass_tube_fuse__* requirements
    │   ├── power_supply.rst            # Formal HW_REQ__power_supply__* requirements
    │   ├── power_socket.rst            # Formal HW_REQ__power_socket__* requirements
    │   ├── raspi_interface_board.rst   # Formal HW_REQ__raspi_interface_board__* requirements
    │   ├── metering_pump.rst           # Formal HW_REQ__metering_pump__* requirements
    │   ├── peristaltic_pump.rst        # Formal HW_REQ__peristaltic_pump__* requirements
    │   └── ventilation_fan.rst         # Formal HW_REQ__ventilation_fan__* requirements
    ├── verification.rst                # Formal Assembly Verification Checklist (TC__hardware_assembly__*)
    └── images/
        ├── ControlCabinet.png          # Assembled control cabinet photograph
        ├── control_cabinet_schematic.svg  # Exported SVG of schematics/control_cabinet.drawio
        ├── qet_folio_01_power.png      # Exported QElectroTech Folio 1 (Power Supply & Distribution)
        ├── qet_folio_02_ac_actuators.png  # Exported QElectroTech Folio 2 (230 V AC Actuators & K1-K5)
        ├── qet_folio_03_dc_actuators.png  # Exported QElectroTech Folio 3 (12 V DC Actuators & X1)
        ├── qet_folio_04_control_sensors.png  # Exported QElectroTech Folio 4 (RPi HAT & Sensors)
        ├── Main_switch.png             # Eaton IS-16/2 2-pole main load disconnector photograph
        ├── circuit_breaker.png         # EFAPEL 55116 1BP 16 A miniature circuit breaker photograph
        ├── glass_tube_fuse.png         # 5x20 mm time-lag glass tube cartridge fuse photograph
        ├── power_supply.png            # Mean Well NDR-120-12 12 V DC power supply front panel
        ├── power_socket.png            # DIN-rail 230 V AC power socket with energized status LED
        ├── Raspi_with_interface_board.png  # Raspberry Pi with mounted sensor interface board in cabinet
        ├── raspi_interface_board_solo.png  # Assembled custom Raspberry Pi interface board photograph
        ├── raspi_interface_board_rendered.png  # 3D CAD render of the Raspberry Pi interface board
        ├── ventilation_fan.png         # 80x80x25 mm 12 V DC axial ventilation fan photograph
        ├── WaterLevelSensorInOperation.png
        └── Metering_Pump.png
```

## Editing Schematics

### QElectroTech (Multi-Folio IEC 60617 Wiring Diagram)

1. Open `schematics/qelectrotech/aquarium_control_cabinet.qet` directly in
   [QElectroTech](https://qelectrotech.org/) (all IEC 60617 and custom symbols
   are embedded inside the file).
2. After editing, re-export the 4 folios as PNG (`--export-png`) into
   `docs/images/qet_folio_*.png` (or regenerate via
   `schematics/qelectrotech/generate_qet.py`).

### draw.io

1. Open `schematics/control_cabinet.drawio` in [draw.io](https://app.diagrams.net/)
   (desktop app or browser).
2. After editing, export the updated diagram as SVG to
   `docs/images/control_cabinet_schematic.svg` so the central Sphinx
   documentation renders the latest schematic.

## Documentation Integration

This repository contains pure reStructuredText sources under `docs/` without
requiring a local Python or Sphinx installation. When building documentation in
the sibling `../aquariumcontrol-doc` repository:

```bash
cd ../aquariumcontrol-doc
make strict
```

`scripts/sync_components.py` automatically stages `aquariumcontrol-hardware/docs/`
into `aquariumcontrol-doc/docs/_components/hardware/` and validates all
cross-repository links.
