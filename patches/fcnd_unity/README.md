# FCND Unity patches

Applied by `scripts/apply_fcnd_unity_patches.sh` after the README Linux zip
is unpacked. A failed apply fails the image build.

| Patch | Does | Cannot do |
| --- | --- | --- |
| `0001-hil-sidecar-config.patch` | Declare synthesized sensor rates | Make Unity emit HIL |
| `0002-headless-launch.patch` | Xvfb wrapper if the player runs | Create the pad scenario or click **Run Python code** |
| `0003-reset-hook.patch` | Report the reset hook | Respawn on the pad unless the player supports it |

The Unity binary is not rewritten. Release 0.2.1 still only offers scenarios 0–13.
