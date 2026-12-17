# HOTD4 v1.3.34

Windows desktop update. Thanks to BeNaK0 for the Rev A draw sites and layout measurements, and to iamwgf for sharing a controls profile.

- [#14](https://github.com/davidptrssvea/HOTD4-recomp/issues/14) Correct widescreen positioning for the boss and Chapter 3 projectile weak-point markers. The change only affects drawing. Hit detection is unchanged.
- [#16](https://github.com/davidptrssvea/HOTD4-recomp/issues/16) Align P1 and P2 labels, grenades and lives with their ammo columns in 16:9. Keep the existing 4:3 layout.
- [#43](https://github.com/davidptrssvea/HOTD4-recomp/issues/43) The pause menu now swaps compatible occupied keys. The launcher checks saved bindings and asks before leaving with unsaved edits via Back or Esc. Number-row keys follow the same physical positions in both menus and gameplay. Keypad keys remain separate.

Existing profiles are preserved. To change the defaults, bind P1 Coin to 1, then P1 Start to 2 and save. This moves P2 Start to 5.

Tested in Chapter 1 with two players and checked both marker transforms in automated tests. In-fight confirmation on Justice and the Chapter 3 projectile is still welcome.
