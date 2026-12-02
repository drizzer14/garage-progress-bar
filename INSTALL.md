# Garage Progress Bar — Installation Guide

A World of Tanks mod that adds a progress bar to the Garage showing the selected
vehicle's progression at a glance:

- **Tech-tree research** — modules and the next vehicle to unlock.
- **Field Modifications** — the post-progression upgrade ladder.
- **Elite Levels (prestige)** — current grade band and the Tier XI reward track.
- **Tier XI vehicle skill tree** — how many skill-tree upgrades are unlocked out of the total.

It uses the game's own icons and hover tooltips, and refreshes live whenever you
switch vehicles.

---

## Requirements

| Requirement | Detail |
|-------------|--------|
| **Game** | World of Tanks **EU (Wargaming)** client, version **2.4.2.1**. Built for World of Tanks 2.4.2.1. |
| **Dependency** | **OpenWG GameFace** (required). The installer sets this up for you; for a manual install you add it yourself. |
| **Optional** | **Aslain ModMenu** — adds the mod's options to its in-game Modification list window. The installer adds it if missing; without it the bar simply shows everywhere with no options. |

This build targets the Wargaming EU/global client (version 2.4.2.1).

---

## Install with the installer (recommended)

1. Close World of Tanks completely (exit the Game Center launcher too).
2. Run **`GarageProgressBar-Setup-11.0.0.exe`**.
3. Confirm your World of Tanks folder when the installer shows it — the folder that
   contains `version.xml`. The installer detects it automatically in most cases.
4. If a newer version is available on GitHub, the installer offers to download and
   run the latest installer for you — accept to always get the newest build.
5. The installer adds OpenWG GameFace and Aslain ModMenu when your client doesn't
   already have them, then installs the mod into `mods\x.x.x.x\`, where x.x.x.x is your installed game
   version (shown in the launcher / game client), e.g. 2.4.2.1.
6. Start the game and go to the Garage. Adjust the bar from the **Modification list**
   window (added by Aslain ModMenu) if you like.

To remove the mod later, use its entry in Windows **Apps & features**, or re-run the
installer. OpenWG GameFace and Aslain ModMenu stay in place for other mods that use them.

---

## Manual install

1. Get **OpenWG GameFace** from the official WG mod portal (**wgmods.net**) or the
   OpenWG project's GitLab releases, and install its `.wotmod` into your game's
   `mods\x.x.x.x\` folder. If you already run other GameFace mods you likely have it.
   Optionally also install **Aslain ModMenu** and **ModsList** the
   same way for the in-game "Modification list" options window — most modpacks (e.g.
   Aslain's) already include them.
2. Open your World of Tanks folder and the version-matched mods folder inside it:

   ```
   <World of Tanks>\mods\x.x.x.x\
   ```

   Here x.x.x.x is your installed game version (shown in the launcher / game client),
   e.g. 2.4.2.1. After a game update the version changes and you move the mod into the
   new version folder.

3. Copy **`com.14th_ua.garageprogressbar_11.0.0.wotmod`** into that folder.
4. Delete any older version of this mod from the same folder first. **If you used a
   release before the rename, also delete the old `com.drizzer14.wgmod_*.wotmod`** —
   otherwise both load and you get two bars.
5. Fully restart the game client: exit completely and relaunch.

The `mods\x.x.x.x\` folder then holds the OpenWG GameFace `.wotmod` and
`com.14th_ua.garageprogressbar_11.0.0.wotmod`.

---

## Verifying it works

1. Launch the game and go to the **Garage**.
2. Select a vehicle that still has research, field modifications, or elite levels
   remaining.
3. A progress bar appears in the vehicle-parameters area, with the matching header
   icon and a Total-XP readout.
4. Hover the ticks/icons to see tooltips. Switch vehicles and the bar updates.

---

## Troubleshooting

**The bar doesn't show up.**
- Confirm OpenWG GameFace is installed in the same `mods\x.x.x.x\` folder.
- Confirm the `.wotmod` is in the folder matching your client version
  (`mods\x.x.x.x\`).
- Check that no loose copy of the mod sits under `res_mods\x.x.x.x\scripts\client\`,
  which would override the packaged mod. Keep only the `.wotmod` in `mods\x.x.x.x\`.
- Fully restart the client after installing.

**No settings appear for the mod.**
- The mod's options need **Aslain ModMenu** in the same `mods\x.x.x.x\` folder
  (the installer adds it if missing). Without it the bar still works — it just shows
  everywhere with no toggles.
- If the bar is hidden and you want it back, open the **Modification list** window
  (added by Aslain ModMenu), find **Garage Progress Bar**, and uncheck the hide options.

**A game update stopped it from working.**
- Game updates change the version folder. Move the `.wotmod` from the old
  `mods\x.x.x.x\` (old version) into the `mods\x.x.x.x\` of the new version. A new client version may
  also need a rebuilt mod — check for an updated release.

**Special "7×7" / event hangars.**
- Some special battle-mode hangars don't expose the panel the bar attaches to, so the
  bar won't appear there. It returns in the normal Garage.

---

## Uninstalling

Remove the mod through its Windows **Apps & features** entry, or delete
`com.14th_ua.garageprogressbar_11.0.0.wotmod` from `mods\x.x.x.x\`, then restart the client.

---

*Mod by 14th_ua. Built for WoT EU 2.4.2.1.*
