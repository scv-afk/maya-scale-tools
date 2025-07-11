import maya.cmds as cmds

def prepare_scene_for_unity():
    # Configurar la unidad de medida en metros para Unity
    cmds.currentUnit(linear='meter')
    cmds.upAxis(axis='y')  # Unity usa el eje Y como arriba
    
    # Configurar el grid para mejor visualización en Unity
    cmds.grid(size=100, spacing=1, divisions=10)
    
    # Obtener todos los objetos en la escena
    objects = cmds.ls(selection=False, transforms=True)
    
    if not objects:
        cmds.warning("No hay objetos en la escena para preparar.")
        return
    
    # Crear un grupo principal para la exportación
    export_group = "Unity_Export"
    if cmds.objExists(export_group):
        cmds.delete(export_group)
    
    export_group = cmds.group(empty=True, name=export_group)
    
    for obj in objects:
        if obj != export_group:
            # Congelar transformaciones
            cmds.makeIdentity(obj, apply=True, t=1, r=1, s=1, n=0)
            
            # Eliminar historial
            cmds.delete(obj, constructionHistory=True)
            
            # Centrar pivote
            cmds.xform(obj, centerPivots=True)
            
            # Añadir al grupo de exportación
            cmds.parent(obj, export_group)
    
    print("Escena preparada para exportar a Unity.")

# Ejecutar la función
prepare_scene_for_unity()
