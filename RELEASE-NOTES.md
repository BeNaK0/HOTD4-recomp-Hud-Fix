# HOTD4 v1.3.30

- **Key bindings (#43)** The Windows launcher now swaps compatible bindings automatically. It shows both changes before you save and explains conflicts that need a different key.
- **HUD (#44)** The push-down warning is larger and centered in widescreen. The lock and door control panel messages now keep their background pieces together.
- **Windows startup (#35)** Setup recognizes more SDL2 compatibility builds that require SDL3. If Windows reports DLL initialization error `0xC0000142`, the launcher and menu renderer now report which SDL libraries are present.
- **Performance diagnostics (#30)** The desktop OpenGL performance log adds `swap_ms` to help investigate intermittent freezes. This is a diagnostic change. The cause of the reported freezes is still under investigation.

Update from **Updates > Download and install**. For a manual update, extract the Local Builder ZIP, run `Setup.cmd`, and select your existing installation and the same arcade dump to retain settings, saves, and trophies.
