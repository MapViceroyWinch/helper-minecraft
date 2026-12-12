"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Fly Notes': 'Minecraft entry called Fly Notes.',
    'Inventory Editor': 'Preset Inventory Editor on the Minecraft page.',
    'Coordinate Book': 'Preset Coordinate Book on the Minecraft page.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# wrre-9bbc
