# SpaghUI Test Pack

A minimal native SpaghUI custom node pack for testing the Community Registry and Custom Nodes Manager.

- Pack ID / installation folder: `spaghui_manager_test`
- Technical node ID: `spaghui_manager_test` (single `NODE` export)
- Display name: **Manager Test**
- Version: 0.0.1
- Tested with SpaghUI 0.1.3 and the development Custom Nodes Manager.
- License: MIT (see LICENSE).

## Installation

Use the SpaghUI Custom Nodes Manager when Registry installation is available. For manual testing, place the contents of this repository in `data/custom_nodes/spaghui_manager_test/` inside your SpaghUI installation. Enable the pack in the Manager and restart SpaghUI.

No additional Python dependencies, model downloads, GPU, web assets or routes are required.

## Test workflow

Add **Manager Test** and the native **Show Text** node. Connect Manager Test's **Result** output to Show Text's **Text** input. Run with Value = 21. Expected text:

```text
Manager test OK | 21 x 2 = 42
```

Change Value to 7 and run again: `Manager test OK | 7 x 2 = 14`.

The pack also allows testing enable, disable, uninstall and missing-node recovery in the Manager.

## Registry

[SpaghUI Community Registry](https://github.com/tritant/SpaghUI-Registry)
