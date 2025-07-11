import maya.cmds as cmds
import maya.mel as mel

def setup_scene_for_ue5():
    # Configurar unidad de medida a centímetros (UE5 usa cm)
    cmds.currentUnit(linear='cm', angle='deg', time='ntsc')
    
    # Configurar el eje Z como el frontal (UE5 usa Z-Up)
    cmds.upAxis(axis='z')
    
    # Ajustar la grilla para trabajar en escala de UE5
    cmds.grid(size=1000, spacing=10, divisions=10)
    
    # Configurar el sistema de coordenadas para exportación en FBX
    mel.eval('FBXExportConvertUnitString "cm";')  # Asegurar que la escala es 1:1
    mel.eval('FBXExportUpAxis z;')  # Definir eje Z como arriba
    
    print("Escena configurada correctamente para exportar a Unreal Engine 5.")
    
setup_scene_for_ue5()
