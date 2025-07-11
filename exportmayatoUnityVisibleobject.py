import maya.cmds as cmds
import os

def export_visible_meshes_for_unity(output_dir):
    """Exporta solo los objetos visibles de la escena para Unity con escala adecuada."""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Configuración de la escala para Unity (1 unidad = 1 metro)
    scale_factor = 1.0

    # Obtiene todos los objetos tipo 'transform' en la escena
    all_meshes = cmds.ls(type='transform')
    
    for mesh in all_meshes:
        # Verifica si el objeto tiene formas y si es un mesh
        shapes = cmds.listRelatives(mesh, shapes=True, fullPath=True)
        if not shapes or cmds.nodeType(shapes[0]) != 'mesh':
            continue

        # Verifica si el objeto es visible
        if not cmds.getAttr(f"{mesh}.visibility"):
            print(f"Skipping invisible mesh: {mesh}")
            continue
        
        # Verifica si el mesh está habilitado para renderizar
        if not cmds.getAttr(f"{shapes[0]}.intermediateObject"):
            # Define el nombre limpio del archivo
            sanitized_name = mesh.replace(":", "_").replace("|", "_")
            export_path = os.path.join(output_dir, f"{sanitized_name}.fbx")
            
            try:
                # Selecciona el objeto actual
                cmds.select(mesh, r=True)
                
                # Congela transformaciones y elimina historial
                cmds.makeIdentity(apply=True, translate=True, rotate=True, scale=True)
                cmds.delete(ch=True)
                
                # Ajusta la escala para Unity
                cmds.xform(mesh, scale=[scale_factor, scale_factor, scale_factor])
                
                # Exporta a FBX
                cmds.file(export_path, force=True, options="v=0;", type="FBX export", pr=True, es=True)
                print(f"Exported visible mesh: {mesh} to {export_path}")
            except Exception as e:
                print(f"Failed to export {mesh}: {e}")

# Ruta de salida (cámbiala según tu necesidad)
output_directory = "D:\FBXtoFab\Correciones2\Cushion_01\Models_LODs\Cushion_LOD02_01"  # Cambia esta ruta según tus necesidades

# Llama a la función
export_visible_meshes_for_unity(output_directory)
