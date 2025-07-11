import maya.cmds as cmds
import os
import re  # Para limpiar nombres de archivo

def sanitize_name(name):
    """Elimina caracteres no válidos para nombres de archivo en Windows."""
    return re.sub(r'[<>:"/\\|?*]', '_', name)

def export_meshes_to_unity(output_dir):
    # Asegúrate de que el directorio de salida existe
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Configuración de la escala para Unity (escala = 1 unidad en Maya = 1 metro en Unity)
    scale_factor = 0.01  # Maya usa cm por defecto, y Unity usa metros

    # Obtén todos los objetos de tipo 'transform' en la escena
    all_meshes = cmds.ls(type='transform')

    for mesh in all_meshes:
        # Ignora la transformación si no tiene forma (es decir, no es un mesh)
        shapes = cmds.listRelatives(mesh, shapes=True)
        if not shapes or cmds.nodeType(shapes[0]) != 'mesh':
            continue

        # Limpia el nombre de la malla para que sea válido en el sistema de archivos
        sanitized_name = sanitize_name(mesh)

        # Crea una carpeta para cada mesh usando su nombre limpio
        mesh_dir = os.path.join(output_dir, sanitized_name)
        model_dir = os.path.join(mesh_dir, "Model")
        materials_dir = os.path.join(mesh_dir, "Materials")

        # Crea las subcarpetas "Model" y "Materials"
        if not os.path.exists(model_dir):
            os.makedirs(model_dir)
        if not os.path.exists(materials_dir):
            os.makedirs(materials_dir)

        # Seleccionar el mesh
        cmds.select(mesh, r=True)

        # Congelar transformaciones y eliminar el historial
        cmds.makeIdentity(apply=True, translate=True, rotate=True, scale=True)
        cmds.delete(ch=True)

        # Asegurarse de que el mesh esté triangulado
        cmds.polyTriangulate(mesh)

        # Escalar el mesh para Unity
        cmds.scale(scale_factor, scale_factor, scale_factor, absolute=True)

        # Definir el nombre del archivo de exportación
        export_path = os.path.join(model_dir, f"{sanitized_name}.fbx")

        # Configuración de exportación FBX
        cmds.file(export_path, force=True, options="v=0;", type="FBX export", pr=True, es=True)

        print(f"Exported {mesh} to {export_path}")

# Directorio de salida
output_directory = "D:\\UnityAssets\\Set04_Witchcraft"  # Cambia esta ruta según tus necesidades

# Ejecutar la función
export_meshes_to_unity(output_directory)
