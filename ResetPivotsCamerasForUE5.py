import maya.cmds as cmds

def reset_pivots_and_cameras():
    # Resetear pivotes de todos los objetos
    all_transforms = cmds.ls(type="transform", long=True)
    for obj in all_transforms:
        if cmds.objectType(obj) not in ["camera", "locator"]:
            try:
                cmds.xform(obj, centerPivots=True)
            except:
                print(f"No se pudo resetear el pivote de: {obj}")
    
    # Obtener cámaras predeterminadas de la escena
    default_cameras = ["persp", "top", "front", "side"]
    for cam in default_cameras:
        if cmds.objExists(cam):
            try:
                # Resetear posición y orientación
                cmds.setAttr(f"{cam}.translate", 0, 0, 0)
                cmds.setAttr(f"{cam}.rotate", 0, 0, 0)
                # Ajustar otros atributos, como los valores de focal length
                cmds.setAttr(f"{cam}Shape.focalLength", 35)
            except:
                print(f"No se pudo resetear la cámara: {cam}")

# Ejecutar el script
reset_pivots_and_cameras()
