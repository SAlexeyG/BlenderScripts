import bpy

SOURCE_ARMATURE_NAME = 'Armature.001'
DEST_ARMATURE_NAME = 'Armature'

source_armature = bpy.data.objects[SOURCE_ARMATURE_NAME]
dest_armature = bpy.data.objects[DEST_ARMATURE_NAME]

bones_source = source_armature.pose.bones
bones_dest = dest_armature.pose.bones

bone_dict_source = {bone.name: bone for bone in bones_source}
bone_dict_dest = {bone.name: bone for bone in bones_dest}

bones_queue = []
bones_queue.append(bones_source[0].name)

for bone_name in bones_queue:
    source_bone = bones_source[bone_name]
    dest_bone = bones_dest[bone_name]

    dest_bone.matrix = source_bone.matrix

    for child_bone in source_bone.children:
        if child_bone.name not in bones_queue:
            bones_queue.append(child_bone.name)

    bpy.context.view_layer.update()
