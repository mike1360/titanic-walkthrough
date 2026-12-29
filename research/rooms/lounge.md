# First class lounge: notes and open points (24 December, 17:40)
Files: blender/rooms/lounge.py, blender/tex_fix_lounge.py (cloths), tex_fix_lounge_carve.py (carving), textures tf_lo*.
**Camera of Welch's photograph** (research/refs2/g_lounge_full.jpg, 4903 x 3696, Olympic 1911), room frame: eye -18.06, 54.23, 4.97; yaw -2.795, pitch -.003 (0 looks to the bow, positive to port); vertical field 55.2 degrees. Found from the measured pier, columns and ceiling frames; a second way, from the straight lines alone, gave 55.4 and -2.807.
**Cloths.** Velvet: green is Titanic's own (letter from on board, 11 April 1912), pattern from the photograph, 2.06 by 2.60 ft, its middle is ours. Carpet: Axminster (brochure), pattern from the photograph, strips of 27 in with a half drop of 2.5 ft, colour a guess. Pillows: green after a survivor, net of ribbons from the photograph. Curtains: form from the photograph, colour a guess.
**Differs from MATERIALS-FIRST.** Velvet repeat 2.06 ft (file 1.7); window panes tall and narrow in the photograph (the later description says diamonds).
## Open
- The carpet's pale stems are still a little coarser than in the photograph. Only the picture file changes (tex_fix_lounge.py carp), no new light.
- The carving is simpler than the real one. Which kind of seat stood at which table is a guess where the photograph does not show it.
- The aft starboard door stays shut: the plan does not show what lies behind.

**Open, added 24 December 17:47**
- The door in Welch's photograph is the aft door to port ([-14, 0]). Its panes are clear and daylight and the deck show through them. On the trial page they are dark, because nothing is drawn behind the shut door. The lit sheet I added stands behind the aft door to starboard, which no photograph shows. To settle after the final light: is A Deck drawn through the shut door on the release page? If not, a daylight picture behind the panes.
- Not seen in baked light: the mended table tops, and the carved feet under the panels. All copies take the light of the first one, which now hangs at [-9.75, 59, 3.53]. If they come out black, sort INST['rwfoot'] so that another one is first. The feet and heads on the piers are back in the order that was right in the first trial.
- Start of the visit moved to [2.6, 50.4] (a sofa stood at the old place).
