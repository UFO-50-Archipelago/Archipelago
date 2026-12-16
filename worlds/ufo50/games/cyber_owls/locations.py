from typing import TYPE_CHECKING, NamedTuple

from BaseClasses import Region, ItemClassification, Item, Location
from worlds.generic.Rules import add_rule

from ...constants import get_game_base_id

if TYPE_CHECKING:
    from ... import UFO50World


class LocationInfo(NamedTuple):
    id_offset: int | None
    region_name: str


location_table: dict[str, LocationInfo] = {
    # moscow
    "Moscow - Large Room Lonely Item": LocationInfo(1, "Moscow - Base"),
    "Moscow - Large Room Crate": LocationInfo(2, "Moscow - Base"),
    "Moscow - Large Room Paired Item 1": LocationInfo(3, "Moscow - Base"),
    "Moscow - Large Room Paired Item 2": LocationInfo(4, "Moscow - Base"),
    "Moscow - Item Near Red Key Room": LocationInfo(5, "Moscow - Base"),
    "Moscow - Item In Red Key Room": LocationInfo(6, "Moscow - Base"),
    "Moscow - Item Near Bombable Wall": LocationInfo(7, "Moscow - Base"),
    "Moscow - Item Near Camera": LocationInfo(8, "Moscow - Base"),
    "Moscow - Courtyard Item": LocationInfo(9, "Moscow - Base"),
    "Moscow - Item Near Armory": LocationInfo(10, "Moscow - Base"),
    "Moscow - North of Courtyard Item": LocationInfo(11, "Moscow - Base"),
    "Moscow - North of Courtyard Crate": LocationInfo(12, "Moscow - Base"),
    "Moscow - Item Near Blue Key Room": LocationInfo(13, "Moscow - Base"),
    "Moscow - Camera Terminal": LocationInfo(14, "Moscow - Camera Room"),
    "Moscow - Item Near Camera Terminal": LocationInfo(15, "Moscow - Camera Room"),
    "Moscow - Item Near Green Key Room": LocationInfo(16, "Moscow - Green Key Room"),
    "Moscow - Item In Green Key Room": LocationInfo(17, "Moscow - Green Key Room"),
    "Moscow - Item In Blue Key Room": LocationInfo(18, "Moscow - Blue Key Room"),
    "Moscow - Secret Terminal In Blue Key Room": LocationInfo(19, "Moscow - Blue Key Room"),
    "Moscow - Item Near Hackoon Arena": LocationInfo(20, "Moscow - Hackoon's Domain"),
    "Moscow - Armory Item 1": LocationInfo(21, "Moscow - Armory"),
    "Moscow - Armory Item 2": LocationInfo(22, "Moscow - Armory"),
    "Moscow - Armory Item 3": LocationInfo(23, "Moscow - Armory"),
    "Moscow - Armory Item 4": LocationInfo(24, "Moscow - Armory"),
    # antarctica
    "Antarctica - Secluded Item": LocationInfo(25, "Antarctica - Base"),
    "Antarctica - Item Near Secluded Item": LocationInfo(26, "Antarctica - Base"),
    "Antarctica - South Item": LocationInfo(27, "Antarctica - Base"),
    "Antarctica - Item Near Green Key Terminal": LocationInfo(28, "Antarctica - Base"),
    "Antarctica - Green Key Terminal": LocationInfo(29, "Just Outside H.A.W.K Base"),
    "Antarctica - Enclosed Room Item 1": LocationInfo(30, "Antarctica - Enclosed Room"),
    "Antarctica - Enclosed Room Item 2": LocationInfo(31, "Antarctica - Enclosed Room"),
    "Antarctica - Enclosed Room Item 3": LocationInfo(32, "Antarctica - Enclosed Room"),
    "Antarctica - Southwest Item": LocationInfo(33, "Antarctica - Deep Into Base"),
    "Antarctica - Southwest Crate": LocationInfo(34, "Antarctica - Deep Into Base"),
    "Antarctica - Item Near Secret Terminal": LocationInfo(35, "Antarctica - Deep Into Base"),
    "Antarctica - Secret Terminal Near Guard Maze": LocationInfo(36, "Antarctica - Deep Into Base"),
    "Antarctica - Item In Guard Maze": LocationInfo(37, "Antarctica - Deep Into Base"),
    "Antarctica - Item Near Blue Key Terminal": LocationInfo(38, "Antarctica - Deep Into Base"),
    "Antarctica - Blue Key Terminal": LocationInfo(39, "Skies Over Antarctica"),
    "Antarctica - Item Near Armory": LocationInfo(40, "Antarctica - Deep Into Base"),
    "Antarctica - Item On Winding Path": LocationInfo(41, "Antarctica - Winding Path"),
    "Antarctica - Item After Winding Path": LocationInfo(42, "Antarctica - Winding Path"),
    "Antarctica - Item In Red Key Room": LocationInfo(43, "Antarctica - Red Key Room"),
    "Antarctica - Armory Item 1": LocationInfo(44, "Antarctica - Armory"),
    "Antarctica - Armory Item 2": LocationInfo(45, "Antarctica - Armory"),
    "Antarctica - Armory Item 3": LocationInfo(46, "Antarctica - Armory"),
    "Antarctica - Armory Item 4": LocationInfo(47, "Antarctica - Armory"),
    "Antarctica - Armory Crate": LocationInfo(48, "Antarctica - Armory"),
    "Antarctica - Item Near Kommander's Quarters": LocationInfo(49, "Antarctica - Outside Kommander's Quarters"),
    # other owls' levels & rescue levels
    "Chicago - Item Inside Crate": LocationInfo(50, "Chicago - Outside"),
    "Chicago - Item Held By Grunt": LocationInfo(51, "Chicago - Outside"),
    "Chicago - Item Inside Wall": LocationInfo(52, "Chicago - Inside"),
    "Congo Basin - Item Inside Truck 1": LocationInfo(53, "Congo Basin"),
    "Congo Basin - Item Inside Truck 2": LocationInfo(54, "Congo Basin"),
    "Outside - Item Inside Crate": LocationInfo(55, "Just Outside H.A.W.K Base"),
    "Release Octavio": LocationInfo(56, "GetMeOut"),
    "Release Engle": LocationInfo(57, "GetMeOut"),
    "Release Guin": LocationInfo(58, "GetMeOut"),
    "Release Huxley": LocationInfo(59, "GetMeOut"),
    # bosses
    "Defeat Pyrat": LocationInfo(60, "Chicago - Inside"),
    "Defeat Maniyak And Psycow": LocationInfo(61, "Congo Basin"),
    "Defeat Hackoon": LocationInfo(62, "Moscow - Hackoon's Domain"),
    "Defeat Road Toad": LocationInfo(63, "Hong Kong"),
    "Defeat Dr. Dillo": LocationInfo(64, "Just Outside H.A.W.K Base"),
    "Defeat Kommander's Tank": LocationInfo(65, "Antarctic Fields"),
    "Defeat H.A.W.K Kommander": LocationInfo(66, "Antarctica - Kommander's Quarters"),
    "Destroy H.A.W.K Warhead": LocationInfo(67, "Skies Over Antarctica"),
    # trifecta
    "Garden": LocationInfo(997, "GetMeOut"),
    "Gold": LocationInfo(998, "Antarctic Fields"),
    "Cherry": LocationInfo(999, "Antarctic Fields")
}


def get_locations() -> dict[str, int]:
    return {f"Cyber Owls - {name}": data.id_offset + get_game_base_id("Cyber Owls") for name, data in location_table.items()
            if data.id_offset is not None}


def get_location_groups() -> dict[str, set[str]]:
    location_groups: dict[str, set[str]] = {"Cyber Owls": {f"Cyber Owls - {loc_name}" for loc_name, loc_data in location_table.items()
                                                        if loc_data.id_offset is not None}}
    return location_groups


def create_locations(world: "UFO50World", regions: dict[str, Region]) -> None:
    for loc_name, loc_data in location_table.items():
        if loc_name == "Cherry" and "Cyber Owls" not in world.options.cherry_allowed_games:
            break
        if loc_name in ["Gold", "Cherry"] and "Cyber Owls" in world.goal_games:
            if (loc_name == "Gold" and "Cyber Owls" not in world.options.cherry_allowed_games) or loc_name == "Cherry":
                loc = Location(world.player, f"Cyber Owls - {loc_name}", None, regions[loc_data.region_name])
                loc.place_locked_item(Item("Completed Cyber Owls", ItemClassification.progression, None, world.player))
                add_rule(world.get_location("Completed All Games"), lambda state: state.has("Completed Cyber Owls", world.player))
                regions[loc_data.region_name].locations.append(loc)
                break
        loc = Location(world.player, f"Cyber Owls - {loc_name}", get_game_base_id("Cyber Owls") + loc_data.id_offset,
                       regions[loc_data.region_name])
        regions[loc_data.region_name].locations.append(loc)