
import unreal
import json
import math

JSON_PATH = r"D:\instances.json"
FOLDER_NAME = "Blender_Instances"

MESH_MAP = {
    "SM_Guild_pendant02_LOD0":
        "/Game/temp/SM_Guild_pendant02.SM_Guild_pendant02",

    "SM_Guild_pendant03_LOD0":
        "/Game/temp/SM_Guild_pendant03.SM_Guild_pendant03",
}

# =================================
# 清理上一次生成的内容
# =================================

actors = unreal.EditorLevelLibrary.get_all_level_actors()

for actor in actors:
    if str(actor.get_folder_path()) == FOLDER_NAME:
        unreal.EditorLevelLibrary.destroy_actor(actor)

# =================================
# 读取 JSON
# =================================

with open(JSON_PATH, "r", encoding="utf-8") as f:
    data = json.load(f)

count = 0

# =================================
# 创建模型
# =================================

for item in data["instances"]:

    mesh_path = MESH_MAP.get(item["source"])
    if not mesh_path:
        continue

    mesh = unreal.load_asset(mesh_path)
    if not mesh:
        continue

    loc = item["location"]
    rot = item["rotation"]
    scl = item["scale"]

    location = unreal.Vector(
        loc[0] * 100,
        -loc[1] * 100,
        loc[2] * 100
    )

    rotation = unreal.Rotator(
        -math.degrees(rot[0]),
        -math.degrees(rot[1]),
        -math.degrees(rot[2])
    )

    actor = unreal.EditorLevelLibrary.spawn_actor_from_object(
        mesh,
        location,
        rotation
    )

    if not actor:
        continue

    actor.set_actor_scale3d(unreal.Vector(*scl))

    actor.set_folder_path(FOLDER_NAME)
    actor.set_actor_label(f"{item['source']}_{count:03d}")

    count += 1

unreal.log(f"Blender 导入完成，共生成 {count} 个模型")
