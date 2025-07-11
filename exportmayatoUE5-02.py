import maya.cmds as cmds
import os
import re  # Para limpiar nombres de archivo

def sanitize_name(name):
    """Elimina caracteres no válidos para nombres de archivo en Windows."""
    return re.sub(r'[<>:"/\\|?*]', '_', name)

def export_meshes_to_ue5(output_dir):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    scale_factor = 1.0  # Ajustar si es necesario
    
    all_meshes = cmds.ls(type='transform')
    
    for mesh in all_meshes:
        shapes = cmds.listRelatives(mesh, shapes=True)
        if not shapes or cmds.nodeType(shapes[0]) != 'mesh':
            continue
        
        sanitized_name = sanitize_name(mesh)
        mesh_dir = os.path.join(output_dir, sanitized_name)
        model_dir = os.path.join(mesh_dir, "Model")
        materials_dir = os.path.join(mesh_dir, "Materials")
        
        try:
            os.makedirs(model_dir, exist_ok=True)
            os.makedirs(materials_dir, exist_ok=True)
            
            cmds.select(mesh, r=True)
            cmds.makeIdentity(apply=True, translate=True, rotate=True, scale=True)
            cmds.delete(ch=True)
            cmds.polyTriangulate(mesh)
            cmds.xform(mesh, scale=[scale_factor, scale_factor, scale_factor])
            
            export_path = os.path.join(model_dir, f"{sanitized_name}.fbx")
            cmds.file(export_path, force=True, options="v=0;", type="FBX export", pr=True, es=True)
            print(f"Exported {mesh} to {export_path}")
        except Exception as e:
            print(f"Failed to process {mesh}: {e}")

output_directory = "D:\\UnrealForMarketplace\\Set05_AsiaProps"
export_meshes_to_ue5(output_directory)
