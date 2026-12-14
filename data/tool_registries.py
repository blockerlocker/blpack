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
TEMP_DIR = "blpack_temp"

config = blpack.import_config_settings(f"{Path(__file__).resolve().parent.name}/{Path(__file__).stem}")

if config == {}:
    config = {
        "needs_fist": ["storage","tag"],
        "needs_wood_tool": ["storage","tag"]
    }

blpack.remove_paths([
    "data/blpack/function/registry/needs_wood_tool.mcfunction",
    "data/blpack/function/registry/needs_fist.mcfunction",
    "data/blpack/tags/block/needs_wood_tool.json",
    "data/blpack/tags/block/needs_fist.json"
    ])

blpack.unpack_client(MCVERSION,TEMP_DIR,"data/minecraft/tags/block/mineable/pickaxe.json")
blpack.unpack_client(MCVERSION,TEMP_DIR,"data/minecraft/tags/block/needs_")

all_blocks = blpack.get_registry_data(MCVERSION,"block")

pickaxe = blpack.read_json(f"{TEMP_DIR}/data/minecraft/tags/block/mineable/pickaxe.json")["values"]

other_tool = blpack.read_json(f"{TEMP_DIR}/data/minecraft/tags/block/needs_diamond_tool.json")["values"]\
    + blpack.read_json(f"{TEMP_DIR}/data/minecraft/tags/block/needs_iron_tool.json")["values"]\
    + blpack.read_json(f"{TEMP_DIR}/data/minecraft/tags/block/needs_stone_tool.json")["values"]

pickaxe = blpack.iterate_list(pickaxe,blpack.no_namespace)
other_tool = blpack.iterate_list(other_tool,blpack.no_namespace)

wood_tool = [block for block in pickaxe if block not in other_tool]
blpack.export_registry(config,wood_tool,"needs_wood_tool","block")


fist = [block for block in all_blocks if block not in pickaxe]
for block in ["bedrock","barrier","command_block","repeating_command_block","chain_command_block","light","jigsaw","structure_block","test_block","test_instance_block","structure_void","air","void_air","cave_air","end_portal_frame","end_portal","end_gateway","nether_portal","water","lava"]:
    fist.remove(block)
blpack.export_registry(config,fist,"needs_fist","block")



blpack.remove_paths(TEMP_DIR)