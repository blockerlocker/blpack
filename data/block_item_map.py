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

blpack.remove_paths("data/blpack/function/map/block_item.mcfunction")

item_list = blpack.get_registry_data(MCVERSION,"item")
block_list = blpack.get_registry_data(MCVERSION,"block")

block_placing_item_list = [item for item in item_list if item in block_list and not re.fullmatch("air|wheat",item)]

block_item_map = []
for item in block_placing_item_list:
    block_item_map.append({"item":item,"block":item})

block_item_map.extend([
    {"item": "beetroot_seeds", "block": "beetroots"},
    {"item": "carrot", "block": "carrots"},
    {"item": "cocoa_beans", "block": "cocoa"},
    {"item": "glow_berries", "block": "cave_vines"},
    {"item": "melon_seeds", "block": "melon_stem"},
    {"item": "pitcher_pod", "block": "pitcher_crop"},
    {"item": "potato", "block": "potatoes"},
    {"item": "powder_snow_bucket", "block": "powder_snow"},
    {"item": "pumpkin_seeds", "block": "pumpkin_stem"},
    {"item": "redstone", "block": "redstone_wire"},
    {"item": "string", "block": "tripwire"},
    {"item": "sweet_berries", "block": "sweet_berry_bush"},
    {"item": "torchflower_seeds", "block": "torchflower_crop"},
    {"item": "wheat_seeds", "block": "wheat"}
])

blpack.string_to_file(f"data modify storage blpack:block_item_map all set value {block_item_map}","data/blpack/function/map","block_item.mcfunction")
blpack.tag_append("data/blpack/tags/function","load","blpack:map/block_item")

blpack.tag_append("data/minecraft/tags/function","load","#blpack:load")