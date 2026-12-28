# aquariumcontrol-hardware

Physical hardware documentation, electrical schematics, and component assets for
the **AquariumControl** saltwater aquarium automation system.

## Repository Layout

```text
aquariumcontrol-hardware/
├── schematics/
│   └── control_cabinet.drawio          # Editable draw.io electrical schematic source
└── docs/                               # Pure Sphinx-Needs RST docs (synced by aquariumcontrol-doc)
    ├── index.rst                       # Hardware Documentation overview
    ├── components.rst                  # Formal HW_COMP__* hardware component registry
    ├── control_cabinet.rst             # Control cabinet layout, photo, schematic & requirements table
    ├── main_switch.rst                 # Main 2-pole load disconnector switch (Eaton IS-16/2)
    ├── power_supply.rst                # 12 V DC industrial DIN-rail power supply (Mean Well NDR-120-12)
    ├── raspberry_pi.rst                # Main control unit, hardware interfaces & watchdog
    ├── arduino_relay_actuation.rst     # CONTROLLINO MEGA relay actuator hardware & wiring
    ├── water_level_sensor.rst          # Sump float switch hardware & electrical interface
    ├── metering_pump.rst               # Fresh-water / dosing metering pump hardware
    ├── requirements/
    │   ├── index.rst                   # Hardware Requirements index
    │   ├── control_cabinet.rst         # Formal atomic HW_REQ__cabinet__* requirements
    │   ├── main_switch.rst             # Formal HW_REQ__main_switch__* requirements
    │   └── power_supply.rst            # Formal HW_REQ__power_supply__* requirements
    ├── verification.rst                # Formal Assembly Verification Checklist (TC__hardware_assembly__*)
    └── images/
        ├── ControlCabinet.png          # Assembled control cabinet photograph
        ├── control_cabinet_schematic.svg  # Exported SVG of schematics/control_cabinet.drawio
        ├── power_supply.png            # Mean Well NDR-120-12 12 V DC power supply front panel
        ├── WaterLevelSensorInOperation.png
        └── Metering_Pump.png
```

## Editing Schematics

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
