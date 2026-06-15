#!/usr/bin/env python3

MARKER = b"/Script/SB.SBSaveGame"

ps5_save_file = "ue4savegame.dpx.sav"
pc_save_file = "StellarBladeSave00.sav"
output_file = "ue4savegame.dpx.sav_new"

with open(ps5_save_file, "rb") as f:
    ps5_save_data = f.read()

with open(pc_save_file, "rb") as f:
    pc_save_data = f.read()

ps5_marker_pos = ps5_save_data.find(MARKER)
if ps5_marker_pos == -1:
    raise ValueError(f"Marker not found in {ps5_save_file}")

pc_marker_pos = pc_save_data.find(MARKER)
if pc_marker_pos == -1:
    raise ValueError(f"Marker not found in {pc_save_file}")

# Take the header from the PS5 save and the game data from the PC save
merged_save_data = (
    ps5_save_data[:ps5_marker_pos] +
    pc_save_data[pc_marker_pos:]
)

with open(output_file, "wb") as f:
    f.write(merged_save_data)

print(f"Output file created: {output_file}")
print(f"Marker offset in PS5 save: 0x{ps5_marker_pos:X}")
print(f"Marker offset in PC save: 0x{pc_marker_pos:X}")
print(f"Final file size: {len(merged_save_data)} bytes")
