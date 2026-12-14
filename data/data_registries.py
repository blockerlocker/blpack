import os, sys, urllib.request, re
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

blpack.remove_paths([
    "data/blpack/function/registry/biomes.mcfunction",
    "data/blpack/function/registry/block_placing_items.mcfunction",
    "data/blpack/function/registry/blocks.mcfunction",
    "data/blpack/function/registry/entities.mcfunction",
    "data/blpack/function/registry/items.mcfunction",
    "data/blpack/function/registry/mob_effects.mcfunction",
    "data/blpack/function/registry/mobs.mcfunction",
    "data/blpack/function/registry/non_air_blocks.mcfunction",
    "data/blpack/function/registry/non_mob_entities.mcfunction",
    "data/blpack/tags/block/all.json",
    "data/blpack/tags/block/non_air_blocks.json",
    "data/blpack/tags/entity_type/all.json",
    "data/blpack/tags/entity_type/mobs.json",
    "data/blpack/tags/entity_type/non_mob_entities.json",
    "data/blpack/tags/item/all.json",
    "data/blpack/tags/item/block_placing_items.json"
])

config = blpack.import_config_settings(f"{Path(__file__).resolve().parent.name}/{Path(__file__).stem}")

if config == {}:
    config = {
        "items": ["storage","tag"],
        "blocks": ["storage","tag"],
        "block_placing_items": ["storage","tag"],
        "non_air_blocks": ["storage","tag"],
        "biomes": ["storage","tag"],
        "entities": ["storage","tag"],
        "mobs": ["storage","tag"],
        "non_mob_entities": ["storage","tag"],
        "mob_effects": ["storage","tag"]
    }

item_list = blpack.get_registry_data(MCVERSION,"item")
blpack.export_registry(config,item_list,"items","item","all")

block_list = blpack.get_registry_data(MCVERSION,"block")
blpack.export_registry(config,block_list,"blocks","block","all")

block_placing_item_list = [item for item in item_list if item in block_list and not re.fullmatch("air|wheat",item)]
block_placing_item_list.extend(["beetroot_seeds", "carrot", "cocoa_beans", "glow_berries", "melon_seeds", "pitcher_pod", "potato", "powder_snow_bucket", "pumpkin_seeds", "redstone", "string", "sweet_berries", "torchflower_seeds", "wheat_seeds"])
blpack.export_registry(config,block_placing_item_list,"block_placing_items","item")

non_air_block_list = [block for block in block_list if block not in ["air", "void_air", "cave_air"]]
blpack.export_registry(config,non_air_block_list,"non_air_blocks","block")

biome_list = blpack.get_registry_data(MCVERSION,"worldgen/biome")
blpack.export_registry(config,biome_list,"biomes")

entity_type_list = blpack.get_registry_data(MCVERSION,"entity_type")
blpack.export_registry(config,entity_type_list,"entities","entity_type","all")

mob_list = [mob for mob in entity_type_list if not re.search("_boat|_raft|minecart|potion|item|_display|armor_stand|area_effect_cloud|ball|arrow|firework|llama_spit|trident|skull|wind_charge|cushion|egg|ender_pearl|experience|falling_block|eye_of_ender|fishing_bobber|interaction|leash_knot|lightning_bolt|marker|painting|shulker_bullet|end_crystal|tnt|player|evoker_fangs",mob)]
blpack.export_registry(config,mob_list,"mobs","entity_type")

non_mob_entities_list = [entity for entity in entity_type_list if not entity in mob_list]
blpack.export_registry(config,non_mob_entities_list,"non_mob_entities","entity_type")

mob_effect_list = blpack.get_registry_data(MCVERSION,"mob_effect")
blpack.export_registry(config,mob_effect_list,"mob_effects")

if Path("data/blpack/tags/function/load.json").is_file():
    blpack.tag_append("data/minecraft/tags/function","load","#blpack:load")