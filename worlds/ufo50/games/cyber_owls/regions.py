from typing import NamedTuple, TYPE_CHECKING

from BaseClasses import Region

from .locations import create_locations
from .rules import create_rules

if TYPE_CHECKING:
    from ... import UFO50World


class RegionInfo(NamedTuple):
    rooms: list[str] = []


regions: list[str] = [
    "Menu",  # the non-existent start menu, every game needs a region named "Game Name - Menu"
    "Moscow - Base",  # first guin mission
    "Moscow - Camera Room",  # room with camera terminal
    "Moscow - Green Key Room",  # green key area
    "Moscow - Blue Key Room",  # blue key room
    "Moscow - Hackoon's Domain",  # hallway to boss
    "Moscow - Armory",  # armory
    "Antarctica - Base",  # second guin mission
    "Antarctica - Enclosed Room",  # offshoot room with 3 items
    "Antarctica - Deep Into Base",  # everything that needs the green key, so like half of the damn map
    "Antarctica - Winding Path",  # extra life room
    "Antarctica - Red Key Room",  # red key room
    "Antarctica - Armory",  # armory
    "Antarctica - Outside Kommander's Quarters",  # the room before the boss with 1 check
    "Antarctica - Kommander's Quarters",  # the boss arena
    "Chicago - Outside",  # first octavio mission
    "Chicago - Inside",  # after forklift
    "Just Outside H.A.W.K Base",  # second octavio mission
    "Congo Basin",  # first engle mission
    "Antarctic Fields",  # second engle mission
    "Hong Kong",  # first huxley mission
    "Skies Over Antarctica",  # second huxley mission
    "GetMeOut"  # rescue missions
]


def create_regions_and_rules(world: "UFO50World") -> dict[str, Region]:
    cyber_owls_regions: dict[str, Region] = {}
    for region_name in regions:
        cyber_owls_regions[region_name] = Region(f"Cyber Owls - {region_name}", world.player, world.multiworld)

    create_locations(world, cyber_owls_regions)
    create_rules(world, cyber_owls_regions)

    return cyber_owls_regions
