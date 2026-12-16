import os, sys, urllib.request
from pathlib import Path

os.chdir(Path(__file__).resolve().parent.parent)
sys.path.append(str(Path.cwd()))

if not Path(Path(__file__).resolve().parent).name == "data":
    print(f"!-This module must be stored within the 'data' folder of your pack to generate correctly!")
    input("Press Enter to exit program...")
    sys.exit()

if not Path("blpack.py").is_file():
    with open("blpack.py", "w", encoding="utf-8") as blpack_main:
        blpack_main.write(urllib.request.urlopen("https://raw.githubusercontent.com/blockerlocker/blpack/main/blpack.py").read().decode('utf-8'))

import blpack

MCVERSION = blpack.import_config_version()

DEBUG = False

blpack.remove_paths("data/blpack/function/icon/block.mcfunction")

block_list = blpack.get_registry_data(MCVERSION,"block")

block_icons_list = []

for id in block_list:
    name = id
    color = None

    if name.endswith("_fence_gate"): name = name[0:-11]
    if name.endswith(("_stairs","_button")): name = name[0:-7]
    if name.endswith("_fence"):name = name[0:-6]
    if name.endswith(("_slab","_wall","_pane")): name = name[0:-5]
    if name.startswith("waxed_"): name = name[6:]
    if name.startswith("infested_"): name = name[9:]
    if name.startswith("potted_"): name = name[7:]

    if name.endswith("_pressure_plate") and not "weighted" in name: name = name[0:-15]

    if f"{name}_planks" in block_list: name += "_planks"
    
    if name[-5:] == "_wood": name = f"{name[:-5]}_log"
    if name[-7:] == "_hyphae": name = f"{name[:-7]}_stem"
    if name[-11:] == "moss_carpet": name = f"{name[:-11]}moss_block"
    if name[-7:] == "_carpet": name = f"{name[:-7]}_wool"
    if name[-4:] == "_bed" and name != "straw_bed": name += "_head_up"
    if name[-13:] == "command_block": name += "_back"
    if name[-12:] == "copper_chest": name = f"{name[0:-12]}copper"
    
    if name.endswith(("brick","tile")) : name += "s"
    if name.endswith("cake"): name = "cake_side"
    if name.endswith("_head"): name = f"{name[0:-5]}_spawn_egg"
    if name.endswith("_skull"): name = f"{name[0:-6]}_spawn_egg"
    if name.endswith("copper_golem_statue"): name = "copper_golem_spawn_egg"

    if name in ["copper","purpur","quartz"]: name += "_block"
    if name in ["shelf_mushroom","straw_bed"]: name += "_particle"
    if name in ["magma_block","snow_block"]: name = name[0:-6]
    if name in ["air","cave_air","void_air"]: name = "structure_void"

    if name in ["end_gateway","end_portal"]:
        name = "sculk"
        color = "dark_green"

    if "wall_" in name: name = name.replace("wall_","")
    if "campfire" in name: name += "_fire"
    if "cauldron" in name: name = "cauldron_side"

    if name.startswith("smooth_quartz"): name = "quartz_block_bottom"
    if name.startswith("smooth_red_sandstone"): name = "red_sandstone_top"
    if name.startswith("smooth_sandstone"): name = "sandstone_top"

    if name == "dragon_spawn_egg": name = "ender_dragon_spawn_egg"

    if id == "calibrated_sculk_sensor": name = "calibrated_sculk_sensor_input_side"
    if id == "chiseled_bookshelf": name = "chiseled_bookshelf_occupied"
    if id == "crafter": name = "crafter_north"
    if id == "decorated_pot": name = "flower_pot"
    if id == "dried_ghast": name = "dried_ghast_hydration_0_north"
    if id == "dried_kelp_block": name = "dried_kelp_side"
    if id == "enchanted_golden_apple": name = "golden_apple"
    if id == "ender_chest": name = "end_portal_frame_eye"
    if id == "grindstone": name = "grindstone_round"
    if id == "heavy_weighted_pressure_plate": name = "iron_block"
    if id == "light_weighted_pressure_plate": name = "gold_block"
    if id == "light": name = "light_15"
    if id == "respawn_anchor": name = "respawn_anchor_side4"
    if id == "sticky_piston": name = "piston_top_sticky"
    if id == "stonecutter": name = "stonecutter_saw"
    if id == "test_block": name = "test_block_accept"
    if id == "trial_spawner": name = "trial_spawner_side_inactive"
    if id == "vault": name = "vault_front_off"
    if id == "bamboo_sapling": name = "bamboo_stage0"
    if id == "lava": name = "lava_still"
    if id == "moving_piston": name = "piston_inner"
    if id == "piston_head": name = "piston_side"
    if id == "potted_azalea_bush": name = "potted_azalea_bush_plant"
    if id == "potted_flowering_azalea_bush": name = "potted_flowering_azalea_bush_plant"
    if id == "sniffer_egg": name = "sniffer_egg_not_cracked_north"
    if id == "torchflower_crop": name = "torchflower"
    if id == "wheat": name = "wheat_stage7"

    if id == "redstone_wire":
        name = "redstone_dust_dot"
        color = "#4C0000"

    if id in ["chest","petrified_oak_slab","trapped_chest"]: name = "oak_planks"

    if id in ["bubble_column", "water"]:
        name = "water_still"
        color = "#3F76E4"

    if name in ["ancient_debris","barrel","basalt","bone_block","cactus","composter","dirt_path","enchanting_table","fletching_table","grass_block","hay_block","honey_block","lodestone","mangrove_roots","melon","muddy_mangrove_roots","mycelium","podzol","polished_basalt","pumpkin","quartz_block","reinforced_deepslate","scaffolding","sculk_catalyst","sculk_sensor","sculk_shrieker","target","tnt","azalea","flowering_azalea","bell","pitcher_crop"]\
    or any(string in name for string in ["pillar","froglight"]):
        name += "_side"
    if name in ["bee_nest","beehive","blast_furnace","crafting_table","dispenser","dropper","furnace","loom","observer","smithing_table","smoker","sunflower"]:
        name += "_front"
    if name in ["anvil","big_dripleaf","cartography_table","chipped_anvil","damaged_anvil","daylight_detector","end_portal_frame","jigsaw","jukebox","large_fern","lectern","lilac","peony","piston","rose_bush","small_dripleaf","smooth_red_sandstone","smooth_sandstone","tall_grass","tall_seagrass"]\
    or name.endswith("_door"):
        name += "_top"
    if name in ["suspicious_gravel","suspicious_sand","brittle_ice","frosted_ice","fire","soul_fire"]:
        name += "_0"
    if name in ["cocoa","nether_wart"]:
        name += "_stage2"
    if name in ["beetroots","carrots","potatoes","sweet_berry_bush"]:
        name += "_stage3"
    if id in ["sulfur_spike","pointed_dripstone"]:
        name += "_down"
    if id in ["pale_hanging_moss","icicle","sulfur_spike","pointed_dripstone"]:
        name += "_tip"

    
    sprite = f"block/{name}"
    atlas = "blocks"


    if name in ["structure_void","barrier","hopper"]\
    or id in ["light","pitcher_plant", "sea_pickle"]\
    or name.endswith(("_sign","_spawn_egg")):
        sprite = f"item/{name}"
        atlas = "items"

    if name[-7:] == "_banner":
        sprite = name
        atlas = "map_decorations"

    if id == "leaf_litter":
        color = "#A37546"

    if id == "mangrove_leaves":
        color = "#92c648"

    if id == "spruce_leaves":
        color = "#619961"

    if id == "birch_leaves":
        color = "#80a755"

    if id == "lily_pad":
        color = "#208030"

    if id in ["short_grass","tall_grass","bush","fern","large_fern"]\
    or name in ["fern"]:
        color = "#7cbd6b"

    if id in ["oak_leaves","jungle_leaves","acacia_leaves","dark_oak_leaves","vine"]:
        color = "#48b518"
    
    icon = {"id":id,"icon":{"sprite":sprite,"atlas":atlas}}

    if "player" in id:
        icon = {"id":id,"icon":{"player":"MHF_Steve"}}

    if not color == None:
        icon["icon"]["color"] = color
    block_icons_list.append(icon)

blpack.string_to_file(f"data modify storage blpack:icon all.block set value {block_icons_list}","data/blpack/function/icon","block.mcfunction")

blpack.tag_append("data/blpack/tags/function","load","blpack:icon/block")
blpack.tag_append("data/minecraft/tags/function","load","#blpack:load")

if DEBUG == True: blpack.json_to_file({"values":block_icons_list},"debug","item_icons")