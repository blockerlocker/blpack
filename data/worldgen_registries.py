import os, sys, urllib.request, json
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
        "overworld_blocks": ["storage","tag"],
        "nether_blocks": ["storage","tag"],
        "end_blocks": ["storage","tag"]
    }

def no_namespace(string):
    if string.startswith("minecraft:"): return string[10:]
    else: return (string)

def format_list(list):
    new_list = []
    for string in list:
        new_list.append(no_namespace(string))
    return new_list

def feature_loop(dimension,index):  
    if index < len(worldgen_dict["features"][dimension]):
        feature = no_namespace(worldgen_dict["features"][dimension][index])

        if Path(f"{TEMP_DIR}/data/minecraft/worldgen/feature/{feature}.json").is_file():
            feature_data = blpack.read_json(f"{TEMP_DIR}/data/minecraft/worldgen/feature/{feature}.json")

            subfeature_loop(dimension,feature_data)
        if Path(f"{TEMP_DIR}/data/minecraft/worldgen/placed_feature/{feature}.json").is_file():
            feature_data = blpack.read_json(f"{TEMP_DIR}/data/minecraft/worldgen/placed_feature/{feature}.json")

            subfeature_loop(dimension,feature_data)
        feature_loop(dimension,index+1)

def subfeature_loop(dimension,feature_data):
    if "features" in feature_data:
        for entry in feature_data["features"]:
            if isinstance(entry,str):
                subfeature = no_namespace(entry)
                if not subfeature in worldgen_dict["features"][dimension]:
                    worldgen_dict["features"][dimension].append(subfeature)
            elif isinstance(entry,dict):
                subfeature_loop(dimension,entry)
    if "feature" in feature_data:
        if isinstance(feature_data["feature"],str):
            subfeature = no_namespace(feature_data["feature"])
            if not subfeature in worldgen_dict["features"][dimension]:
                worldgen_dict["features"][dimension].append(subfeature)
        elif isinstance(feature_data["feature"],dict):
            subfeature_loop(dimension,feature_data["feature"])

blpack.unpack_client(MCVERSION,TEMP_DIR,"data/minecraft/tags/worldgen/biome")
blpack.unpack_client(MCVERSION,TEMP_DIR,"data/minecraft/worldgen/biome")
blpack.unpack_client(MCVERSION,TEMP_DIR,"data/minecraft/worldgen/material_rule")
blpack.unpack_client(MCVERSION,TEMP_DIR,"data/minecraft/worldgen/feature")
blpack.unpack_client(MCVERSION,TEMP_DIR,"data/minecraft/worldgen/placed_feature")

block_list = blpack.get_registry_data(MCVERSION,"block")

worldgen_dict = {
    "biomes": {
        "overworld": blpack.read_json(f"{TEMP_DIR}/data/minecraft/tags/worldgen/biome/is_overworld.json")["values"],
        "nether": blpack.read_json(f"{TEMP_DIR}/data/minecraft/tags/worldgen/biome/is_nether.json")["values"],
        "end": blpack.read_json(f"{TEMP_DIR}/data/minecraft/tags/worldgen/biome/is_end.json")["values"]
    },
    "features": {
        "overworld": [],
        "nether": [],
        "end": []
    },
    "blocks": {
        "overworld": [],
        "nether": [],
        "end": []
    }
}

for dimension in worldgen_dict["biomes"]:
    biome_list = format_list(worldgen_dict["biomes"][dimension])

    for biome in biome_list:
        if Path(f"{TEMP_DIR}/data/minecraft/worldgen/biome/{biome}.json").is_file():
            biome_data = blpack.read_json(f"{TEMP_DIR}/data/minecraft/worldgen/biome/{biome}.json")
            
            if "features" in biome_data:
                raw_features = biome_data["features"]

                for featureset in raw_features:
                    for feature in featureset:
                        if not feature in worldgen_dict["features"][dimension]:
                            worldgen_dict["features"][dimension].append(feature)

    feature_loop(dimension,0)

    feature_list = format_list(worldgen_dict["features"][dimension])

    for feature in feature_list:
        for folder in ["feature","placed_feature"]:
            if Path(f"{TEMP_DIR}/data/minecraft/worldgen/{folder}/{feature}.json").is_file():
                feature_data = blpack.read_json(f"{TEMP_DIR}/data/minecraft/worldgen/{folder}/{feature}.json")

                for key in ["replaceable_blocks","valid_blocks"]:
                    if key in feature_data:
                        feature_data.pop(key)

                feature_string = json.dumps(feature_data)
        
                for block in block_list:
                    if block in ["beehive"]: continue
                    
                    if f"\"minecraft:{block}\"" in feature_string and block not in worldgen_dict["blocks"][dimension]:
                        worldgen_dict["blocks"][dimension].append(block)

material_rules = [path for path in Path(f"{TEMP_DIR}/data/minecraft/worldgen/material_rule").rglob("*") if path.is_file()]

for ruleset in material_rules:
    if ruleset.stem == "nether":
        dimension = "nether"
    elif ruleset.stem == "end":
        dimension = "end"
    else:
        dimension = "overworld"

    rule_data = blpack.read_json(ruleset)
    
    rule_string = json.dumps(rule_data)

    for block in block_list:
        if f"\"minecraft:{block}\"" in rule_string and block not in worldgen_dict["blocks"][dimension]:
            worldgen_dict["blocks"][dimension].append(block)

for dimension in worldgen_dict["blocks"]:
    blpack.export_registry(config,worldgen_dict["blocks"][dimension],f"{dimension}_blocks","block")

blpack.remove_paths(TEMP_DIR)