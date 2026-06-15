# Stellar Blade PC to PS5 Save Converter

This tool is designed to convert **Stellar Blade** save files from the **PC version** into a save that can be used on the **PS5 version**.

## Requirements

- A **jailbroken PS5**.
- A valid PS5 Stellar Blade save file (`ue4savegame.dpx.sav`).
- A Stellar Blade PC save file (`StellarBladeSave00.sav`).

## Recommended Tool

For exporting and importing PS5 save data, **GarlicMgr** is highly recommended, as it provides a simple and reliable way to manage save files on a jailbroken PS5.

## Windows Save Location

The PC save files are typically located in:

```text
%LOCALAPPDATA%\SB\Saved\SaveGames\
```

You should find files such as:

```text
StellarBladeSave00.sav
```

## Usage

1. Place the following files in the same folder as the converter script:
   - `ue4savegame.dpx.sav` (exported from your PS5 save)
   - `StellarBladeSave00.sav` (from the PC version)

2. Run the script.

3. The script will generate a new file:

   ```text
   ue4savegame.dpx.sav_new
   ```

4. Create a new folder and copy the generated file into it.

5. Rename:

   ```text
   ue4savegame.dpx.sav_new
   ```

   to:

   ```text
   ue4savegame.dpx.sav
   ```

6. Copy the original `sce_sys` folder from the exported PS5 save into the same new folder.

The resulting folder structure should look like this:

```text
ConvertedSave/
├── ue4savegame.dpx.sav
└── sce_sys/
```

7. Import this folder back to the PS5 using GarlicMgr, replacing the original save.

## How It Works

The converter takes:

- The PS5-specific save header and metadata from the PS5 save.
- The game progress and player data from the PC save.

It then combines them into a new save file compatible with the PS5 version of the game.

## PS5 to PC Conversion

The reverse operation (converting a PS5 save to a PC save) should theoretically be possible by simply swapping the source files used by the script, causing the PC save header to be preserved while importing the game data from the PS5 save.

I have not personally tested this conversion.

## Credits

I research the format difference between the two saves and find out the two version are very similar, with a different header but with the same data inside and without any checksum, make it easy to edit.
I tried some online tool but without any success, they all failed to let me export/import the data inside correctly.
So I developed this tool with the help of ChatGPT and I have been personally tested it with great success, it also unlock all the archivements I had in the Steam version when I load it the first time.

Special thanks to my girlfriend for lending me her PC so I could play Stellar Blade, and for gifting me her PS5 and allowing me to jailbreak it for research and testing purposes.
She is simply the best girlfriend in the world. ❤️

## Important

- Always keep backups of your original PS5 and PC save files.
- Overwriting a save is irreversible unless you have a backup.

## Disclaimer

This tool is provided as-is for personal use. Use it at your own risk and always keep backup copies of your save data before modifying or importing files.
