from typing import TYPE_CHECKING, NamedTuple

from BaseClasses import ItemClassification as IC, Item

from ...constants import get_game_base_id

if TYPE_CHECKING:
    from ... import UFO50World

class ItemInfo(NamedTuple):
    id_offset: int
    classification: IC
    quantity: int


item_table: dict[str, ItemInfo] = {
    "Progressive Octavio Mission": ItemInfo(0, IC.progression, 2),
    "Progressive Engle Mission": ItemInfo(1, IC.progression, 2),
    "Progressive Huxley Mission": ItemInfo(2, IC.progression, 2),
    "Rescue Missions": ItemInfo(3, IC.progression, 1),
    "Progressive Red Keycard": ItemInfo(4, IC.progression, 2),
    "Progressive Green Keycard": ItemInfo(5, IC.progression, 2),
    "Progressive Blue Keycard": ItemInfo(6, IC.progression, 2),
    "Grenade": ItemInfo(7, IC.progression, 10),
    "Forklift Key": ItemInfo(8, IC.progression, 1),
    "Progressive Camera Outage": ItemInfo(9, IC.useful, 2),
    "3 Bullets": ItemInfo(10, IC.useful, 9),
    "3 Tranquilizers": ItemInfo(11, IC.useful, 9),
    "Smoke Bomb": ItemInfo(12, IC.filler, 10),
    "Extra Owl": ItemInfo(13, IC.filler, 0)
}


# this is for filling out item_name_to_id, it should be static regardless of yaml options
def get_items() -> dict[str, int]:
    return {f"Cyber Owls - {name}": data.id_offset + get_game_base_id("Cyber Owls") for name, data in item_table.items()}


# this should return the item groups for this game, independent of yaml options
# you should include a group that contains all items for this game that is called the same thing as the game
def get_item_groups() -> dict[str, set[str]]:
    item_groups: dict[str, set[str]] = {"Cyber Owls": {f"Cyber Owls - {item_name}" for item_name in item_table.keys()}}
    return item_groups


def create_item(item_name: str, world: "UFO50World", item_class: IC = None) -> Item:
    base_id = get_game_base_id("Cyber Owls")
    if item_name.startswith("Cyber Owls - "):
        item_name = item_name.split(" - ", 1)[1]
    item_data = item_table[item_name]
    return Item(f"Cyber Owls - {item_name}", item_class or item_data.classification,
                base_id + item_data.id_offset, world.player)


# for when the world is getting the items to place into the multiworld's item pool
# you must pass in the world class as the argument
def create_items(world: "UFO50World") -> list[Item]:
    items_to_create: dict[str, int] = {item_name: data.quantity for item_name, data in item_table.items()}
    cyber_owls_items: list[Item] = []
    for item_name, quantity in items_to_create.items():
        for _ in range(quantity):
            cyber_owls_items.append(create_item(item_name, world))
    return cyber_owls_items


def get_filler_item_name(world: "UFO50World") -> str:
    return "Cyber Owls - Extra Owl"


