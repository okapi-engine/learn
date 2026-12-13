# The editor at a glance

When a project opens, okapi shows the editor. It is made of panels, and each panel has one job. This lesson names them so the next lessons can point at them.

![The editor with a new project open](images/editor-tour.jpg)

## The panels

1. **The menu bar**: File, Edit, View, Window, Tools, Services and Help. **File** has the build commands, **Edit** has Undo and Redo, and **Window** opens the panels and tool windows.
2. **Hierarchy**: every object in the scene, as a tree. At the top is the scene picker (`New Scene`) with buttons for the project's scenes, and under it the **+** button that creates objects, and a search box.
3. **Scene view**: the 3D view where you look at the scene and move things. The **Game** tab beside it shows what the player sees when the game runs.
4. **Inspector**: the settings of what you selected. Click an object and its parts show up here as cards: **Transform** (where it is), a model, a light and so on.
5. **Files**: the files of the project. **Folders** on the left, the files of the open folder on the right. The **Timeline** and **Logic** tabs share this place.
6. **Console**: messages from the editor and from your game while it runs. Errors and warnings are counted at its top.
7. **Play, Pause and Step**: start and stop the game inside the editor.

At the very bottom is the status bar. On its right it tells you whether the scene is **Saved** or has **Unsaved changes**.

## Select something

Click **Sun** in the Hierarchy. It is highlighted, and the Inspector shows its cards: its name at the top, then **Transform** and **Sun Light**. Click **Plane** and the Inspector changes to the plane's cards. Press `Esc` to select nothing.

You can also click an object in the Scene view to select it.

## Arrange the panels

You can drag a panel by its tab to another place, or drop it onto another panel to make tabs. If you close a panel by mistake, open it again from **Window**. **Window > Layout > Reset to Default** puts everything back where it started.

These shortcuts hide and show panels quickly:

- `Alt+Shift+←`: the Hierarchy
- `Alt+Shift+→`: the Inspector
- `Alt+Shift+↓`: Files, Timeline and Logic
- `Alt+Shift+↑`: only the Scene view, or back to the full layout

> **Tip:** **View > Keyboard Shortcuts** (`Ctrl+/`) lists every shortcut of the editor.

Next, you learn to move around in the Scene view.
