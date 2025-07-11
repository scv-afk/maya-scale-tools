import maya.cmds as cmds
import os

def export_meshes_to_unity(output_dir):
    # Asegúrate de que el directorio de salida existe
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Configuración de escala para Unity (escala = 1 unidad en Maya = 1 metro en Unity)
    scale_factor = 1.0  # Cambiar si se necesita ajustar la escala
    
    # Obtén todos los objetos de tipo 'transform' en la escena
    all_meshes = cmds.ls(type='transform')
    
    for mesh in all_meshes:
        # Ignora la transformación si no tiene forma (es decir, no es un mesh)
        if not cmds.listRelatives(mesh, shapes=True):
            continue
        
        # Crea una carpeta para cada mesh usando su nombre
        mesh_dir = os.path.join(output_dir, mesh)
        model_dir = os.path.join(mesh_dir, "Model")
        texture_dir = os.path.join(mesh_dir, "Textures")
        
        # Crea las subcarpetas "Model" y "Textures"
        if not os.path.exists(model_dir):
            os.makedirs(model_dir)
        if not os.path.exists(texture_dir):
            os.makedirs(texture_dir)
        
        # Selecciona el mesh
        cmds.select(mesh)
        
        # Restablece la posición, escala y corrige la rotación para Unity
        cmds.setAttr(f"{mesh}.translateX", 0)
        cmds.setAttr(f"{mesh}.translateY", 0)
        cmds.setAttr(f"{mesh}.translateZ", 0)
        
        cmds.setAttr(f"{mesh}.rotateX", 0)
        cmds.setAttr(f"{mesh}.rotateY", 0)
        cmds.setAttr(f"{mesh}.rotateZ", 0)
        
        cmds.setAttr(f"{mesh}.scaleX", 1)
        cmds.setAttr(f"{mesh}.scaleY", 1)
        cmds.setAttr(f"{mesh}.scaleZ", 1)
        
        # Aplica una rotación correctiva de -90 grados en X para que quede de pie en Unity
        cmds.rotate(-90, 0, 0, mesh, relative=True, objectSpace=True)
        
        # Define el nombre del archivo de exportación
        export_path = os.path.join(model_dir, f"{mesh}.fbx")
        
        # Exporta el mesh a la carpeta "Model"
        cmds.file(export_path, force=True, options="v=0;", type="FBX export", pr=True, es=True)
        print(f"Exported {mesh} to {export_path}")

# Directorio de salida
output_directory = "C:/path/to/your/export/directory"  # Cambia esta ruta según tus necesidades

# Ejecuta la función
export_meshes_to_unity(output_directory)
