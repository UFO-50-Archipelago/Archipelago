from typing import TYPE_CHECKING

from BaseClasses import Region, CollectionState
from worlds.generic.Rules import set_rule, CollectionRule

if TYPE_CHECKING:
    from ... import UFO50World

octa = "Cyber Owls - Progressive Octavio Mission"
engl = "Cyber Owls - Progressive Engle Mission"
huxl = "Cyber Owls - Progressive Huxley Mission"
resc = "Cyber Owls - Rescue Missions"
red = "Cyber Owls - Progressive Red Keycard"
green = "Cyber Owls - Progressive Green Keycard"
blue = "Cyber Owls - Progressive Blue Keycard"
nade = "Cyber Owls - Grenade"
fork = "Cyber Owls - Forklift Key"

def create_rules(world: "UFO50World", regions: dict[str, Region]) -> None:
    player = world.player

    # connections
    regions["Menu"].connect(regions["Moscow - Base"])
    regions["Moscow - Base"].connect(regions["Moscow - Camera Room"], rule=lambda state: state.has(nade, player))
    regions["Moscow - Base"].connect(regions["Moscow - Green Key Room"], rule=lambda state: state.has(nade, player) or state.has(red, player))
    regions["Moscow - Base"].connect(regions["Moscow - Blue Key Room"], rule=lambda state: state.has(nade, player, 2) or state.has(green, player))
    regions["Moscow - Base"].connect(regions["Moscow - Hackoon's Domain"], rule=lambda state: state.has(green, player))
    regions["Moscow - Base"].connect(regions["Moscow - Armory"], rule=lambda state: state.has(blue, player))
    regions["Moscow - Hackoon's Domain"].connect(regions["Antarctica - Base"], rule=lambda state: state.has_all((octa, engl, huxl, fork), player))
    regions["Antarctica - Base"].connect(regions["Antarctica - Enclosed Room"], rule=lambda state: state.has(nade, player))
    regions["Antarctica - Base"].connect(regions["Antarctica - Deep Into Base"], rule=lambda state: state.has(green, player, 2))
    regions["Antarctica - Deep Into Base"].connect(regions["Antarctica - Winding Path"], rule=lambda state: state.has(nade, player))
    regions["Antarctica - Base"].connect(regions["Antarctica - Red Key Room"], rule=lambda state: state.has(blue, player, 2))
    regions["Antarctica - Deep Into Base"].connect(regions["Antarctica - Armory"], rule=lambda state: state.has(red, player, 2))
    regions["Antarctica - Deep Into Base"].connect(regions["Antarctica - Outside Kommander's Quarters"], rule=lambda state: state.has(blue, player, 2) or (state.has(red, player, 2) and state.has(nade, player)))
    regions["Antarctica - Armory"].connect(regions["Antarctica - Kommander's Quarters"], rule=lambda state: state.has(blue, player, 2) or state.has(nade, player))
    regions["Moscow - Base"].connect(regions["Chicago - Outside"], rule=lambda state: state.has(octa, player))
    regions["Chicago - Outside"].connect(regions["Chicago - Inside"], rule=lambda state: state.has(fork, player))
    regions["Moscow - Base"].connect(regions["Congo Basin"], rule=lambda state: state.has(engl, player))
    regions["Moscow - Base"].connect(regions["Hong Kong"], rule=lambda state: state.has(huxl, player))
    regions["Antarctica - Base"].connect(regions["Just Outside H.A.W.K Base"], rule=lambda state: state.has(octa, player, 2))
    regions["Antarctica - Kommander's Quarters"].connect(regions["Antarctic Fields"], rule=lambda state: state.has(engl, player, 2))
    regions["Antarctica - Deep Into Base"].connect(regions["Skies Over Antarctica"], rule=lambda state: state.has(huxl, player, 2))
    regions["Moscow - Base"].connect(regions["GetMeOut"], rule=lambda state: state.has(resc, player))