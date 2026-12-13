# okapi lessons

The tutorials of the okapi Hub's **Learn** tab. The editor does not carry them: it downloads
`learn.json`, the lessons it names and their pictures from the lesson server and keeps a copy in
`%LOCALAPPDATA%/okapi/cache/learn/` for offline use (`editor-rs/app/src/shell/learn.rs` in
okapi-editor). The server mirrors this repository's files as they are.

```
learn.json                      the modules and their lessons, in order, and the version
01-first-scene/
  01-create-project.md          one lesson
  ...
  images/*.jpg                  the lesson pictures
02-materials/ ...
check.py                        checks the lessons before a publish
```

## Publishing

1. Raise `version` in learn.json (any new text, e.g. the date). An unchanged version makes Hubs
   take only files they do not have yet; a new one makes them take all of them again.
2. `python check.py`.
3. Push to `main`.

## Trying a change before publishing

Serve this folder and point a test editor at it:

```bat
python -m http.server 7851 --bind 127.0.0.1
set OKAPI_LEARN_URL=http://127.0.0.1:7851
okapi.exe
```

## The server

GitHub Pages serves this public repository's `main` branch as it is at
https://okapi-engine.github.io/learn/ (the editor's `learn::DEFAULT_URL`; `OKAPI_LEARN_URL`
overrides it at build time or run time). A push to `main` is live within a minute or two, and
Hubs take it the next time their Learn tab opens.

## learn.json

```json
{ "version": "2026-12-13",
  "modules": [
  { "title": "Your first scene",
    "summary": "One line under the title.",
    "lessons": [
      { "title": "Create a project", "file": "01-first-scene/01-create-project.md", "minutes": 4 },
      { "title": "A planned lesson" }
    ] } ] }
```

A lesson without `file` is planned: the list shows it dimmed with "Soon". A module with no written
lesson shows "Soon" too, so the whole plan is visible while it is being written. `minutes` is the
time to read and do the lesson.

## A lesson file

A small Markdown:

- `# Title` (first line; the reader shows the title from learn.json), `## Heading`, `### Small heading`
- paragraphs (lines join until a blank line)
- `1.` numbered and `-` bulleted lists; indent a line by two spaces to continue an item, or to
  nest a bulleted list under a numbered step
- `**bold**` for the names of buttons, menus, panels and fields, exactly as the editor spells them
- `` `code` `` (shown in the accent colour) for keys (`Ctrl+S`), values to type (`-2`) and file names
- `> **Tip:** ...` for a tip box
- `![caption](images/picture.jpg)` alone on its line: a picture, path relative to the lesson's
  folder; the text in brackets is shown as its caption
- ``` fences for code (Luau)
- `---` a line

Nothing else is parsed (no links, tables or HTML); keep lessons to these.

## Writing rules

- English, short sentences, second person ("Click **Play**"). Name things exactly as the UI does.
- One lesson does one thing, 4 to 10 minutes. Start with what the reader will make, end with what
  comes next.
- Every step must work in the current editor. Check each lesson in a test editor before it ships
  (see below), and update the lessons when the UI they describe changes.
- Pictures: JPG, quality about 85, at most 1460 px wide, from a 1600 x 1000 editor window (the reader
  scales them to its width). Crop to the part the step is about when the whole window would be too
  small to read.

## Checking a lesson and taking its pictures

Run a test editor next to your own: a release build with its own MCP port and user folders, so it
never touches your projects or recent list:

```bat
set APPDATA=<scratch>\appdata
set LOCALAPPDATA=<scratch>\localappdata
set SE_MCP_PORT=7841
target\release\okapi.exe <scratch>\projects\MyFirstGame
```

Do the steps (by hand, or through the MCP tools on that port) and take pictures with the MCP
`screenshot` tool (`target: "window"`; `record_start` with `width`/`height` sets the window size
first). For menus and dialogs, start a run with a screenshot hook, e.g.:

- `SE_SHOT=<png> SE_WINDOW=1600x1000` with `SE_HIER="create;sub:Primitive"` (the Create menu),
  `SE_SETTINGS=scene` (Scene settings), `SE_ENV_PICKER=1` (Select sky), `SE_SELECT=<eid>`,
  `SE_FILES=menubg` (the Files menu)
- the Hub: `SE_WELCOME=create SE_CREATE_TITLE="My First Game" SE_CREATE_TEMPLATE=pc`, and this page:
  `SE_WELCOME=learn`, `SE_LEARN=01-first-scene/03-move-around.md`, `SE_LEARN_SCROLL=<px>`, `SE_THEME=light`

`python check.py` checks that learn.json reads and that every lesson and picture it names is here
(GitHub runs it on every push).

## The module plan

1. **Your first scene** (written): create a project, the editor at a glance, move around the scene,
   add objects and models, light the scene, sky and scene settings, save / scenes / Play.
2. **Materials and looks**: make a material (Files > Create > Material: base colour, metallic,
   roughness), textures, materials on models (material overrides), a first shader graph, fog /
   bloom / grading and Look presets.
3. **Physics**: rigid bodies and gravity, colliders, triggers, forces and impulses.
4. **Game logic**: a first logic graph, keys / touches / input actions, variables and events, Luau
   scripts, prefabs and spawning.
5. **Screen UI**: a canvas and text, buttons, a score and a timer.
6. **Play, test and build**: Play mode and the Game view, build for Windows, build for Android.
7. **Project: Tiny Racer**: plan the game, build the track, a car that drives, the chase camera,
   checkpoints and laps, the race UI, polish and build.
