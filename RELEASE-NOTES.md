# HOTD4 v1.3.37

- Fixes the OpenXR setup error reporting that `mingw-w64-x86_64-openxr-sdk` could not be found. Setup verifies the archived MINGW64 SDK 1.1.62-1 by size and SHA-256 before installing it. A complete existing SDK is reused.

For a new VR installation, download the Local Builder ZIP, extract it, run **Setup.cmd**, and choose **Yes** for OpenXR. To add VR to an existing desktop installation, run the new Setup with your original dump and select the existing installation folder. A compatible headset and an active OpenXR runtime are required to play in VR.

Existing VR installations can use the built-in updater. No game files are included.
