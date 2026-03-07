import maya.cmds as cmds
import maya.mel as mel

"""
TRUE 1:1 Workflow with Unreal Engine 5 Default Cube

GOAL:
In UE5 the default cube = 100cm (1 meter)
We want Maya's DEFAULT cube (1 unit) to equal 1 meter.

Solution:
- Work in METERS inside Maya
- Export in CENTIMETERS to Unreal

Result:
A default Maya cube (1x1x1) = 1 meter in UE5
No manual scaling needed.
"""


def setup_true_ue5_workflow():
    # -------------------------------------------------
    # 1. Set Maya to METERS
    # -------------------------------------------------
    # Now 1 Maya unit = 1 meter
    cmds.currentUnit(linear='m', angle='deg', time='ntsc')

    # Unreal uses Z Up
    cmds.upAxis(axis='z')

    # -------------------------------------------------
    # 2. Grid setup for meters
    # -------------------------------------------------
    # Grid size: 100 meters
    # Grid spacing: 1 meter
    cmds.grid(size=100, spacing=1, divisions=1)

    # -------------------------------------------------
    # 3. FBX Export Settings
    # -------------------------------------------------
    # Convert meters to centimeters on export
    # (1m -> 100cm automatically)
    mel.eval('FBXExportConvertUnitString "cm";')
    mel.eval('FBXExportUpAxis z;')
    mel.eval('FBXExportScaleFactor 1.0;')

    print("Maya now works in METERS.")
    print("1x1x1 cube in Maya = 1 meter in UE5.")
    print("Export will automatically convert to centimeters.")


# Run setup
setup_true_ue5_workflow()
