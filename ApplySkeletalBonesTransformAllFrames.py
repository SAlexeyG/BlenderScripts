import bpy
from bpy_extras import anim_utils

SOURCE_ARMATURE_NAME = "Armature.001"
DEST_ARMATURE_NAME = "Armature"


def apply_animation_to_armature():
    source_armature = bpy.data.objects[SOURCE_ARMATURE_NAME]
    dest_armature = bpy.data.objects[DEST_ARMATURE_NAME]

    bones_source = source_armature.pose.bones
    bones_dest = dest_armature.pose.bones

    bone_dict_source = {bone.name: bone for bone in bones_source}
    bone_dict_dest = {bone.name: bone for bone in bones_dest}

    # Получаем текущий выбранный action
    action = dest_armature.animation_data.action
    slot = dest_armature.animation_data.action_slot

    if not action:
        print("No action found on the destination armature.")
        return

    # Получаем все ключевые кадры в action
    channelbag = anim_utils.action_get_channelbag_for_slot(action, slot)
    fcurves = channelbag.fcurves  # pyright: ignore[reportAttributeAccessIssue]
    frames = set()
    for fcurve in fcurves:
        for keyframe in fcurve.keyframe_points:
            frames.add(int(keyframe.co[0]))

    # Сортируем кадры по порядку
    sorted_frames = sorted(frames)

    # Проходим по каждому кадру и применяем трансформации
    for frame in sorted_frames:
        bpy.context.scene.frame_set(frame)

        bones_queue = []
        bones_queue.append(bones_source[0].name)

        for bone_name in bones_queue:
            source_bone = bone_dict_source[bone_name]
            dest_bone = bone_dict_dest[bone_name]

            dest_bone.matrix = source_bone.matrix

            for child_bone in source_bone.children:
                if child_bone.name not in bones_queue:
                    bones_queue.append(child_bone.name)

            bpy.context.view_layer.update()

        # Вставляем ключевые кадры для всех костей
        for bone in bones_dest:
            bone.keyframe_insert(
                data_path="location"  # pyright: ignore[reportCallIssue]
            )
            bone.keyframe_insert(
                data_path="rotation_quaternion"  # pyright: ignore[reportCallIssue]
            )
            bone.keyframe_insert(data_path="scale")  # pyright: ignore[reportCallIssue]


apply_animation_to_armature()
