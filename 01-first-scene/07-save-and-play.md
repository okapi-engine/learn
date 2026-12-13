# Save, scenes and Play

Your first scene is ready: a plane, an okapi, a crate, a sun, a lamp and a sky. In this last lesson of the module you save it, learn how a project holds several scenes, and see it the way a player will.

## Save

Press `Ctrl+S` to save the scene. The status bar at the bottom right says **Saved**; after any change it says **Unsaved changes** until you save again.

The scene is saved as a file in the `scenes` folder of your project (you can see it in **Files**). okapi also saves the scene each time you press **Play**.

## Scenes

A game is often made of several scenes: a menu, the levels, the end screen. The scene picker at the top of the Hierarchy shows the open scene; click it to open another one. The buttons beside it work on the scenes:

![The scene picker and its buttons at the top of the Hierarchy](images/scene-buttons.jpg)

- **New scene** (the plus in a circle): a new scene with a plane, a sun and a plain sky, like the one you started with.
- **Duplicate scene**: a copy of the open scene.
- **Rename scene**: give it a name, for example `Meadow`.
- **The star**: the game starts with this scene. A filled star means it already does.
- **Delete scene**: deletes the open scene (a project always keeps at least one).

Rename your scene to `Meadow` now.

## A camera for the game

The Scene view is your camera for working. The player sees the game through a **game camera** instead. Add one where you like the view:

1. In the Scene view, fly to a good view of the okapi (hold the right mouse button and use `W` `A` `S` `D`).
2. Press `Esc`, then **+ > Camera**.

The camera is placed just in front of your view, looking the same way. It has a **Game Camera** card in the Inspector: open it to make the camera follow or orbit a target instead of staying fixed. Without a camera of your own, the game uses the view the scene was made with.

## Play

Click **Play** (the triangle at the top of the window). It turns into **Stop**: click it again to stop the game. While it plays, the **Game** tab is in front and shows the scene through the game camera. Next to Play are **Pause** and **Step**, which moves the paused game on by one frame.

![Play mode: the Game view shows the scene through the new camera](images/play.jpg)

> **Tip:** Anything you change while the game is playing is undone when you stop. That is handy for trying things out; make the changes you want to keep after you stop.

There is not much to play yet: nothing moves. That comes in the next modules, where you give your objects materials, physics and logic, and in the end build a whole small game.

## What you learned

- Make a project from a template in the Hub.
- Find your way around the panels and move the editor camera.
- Add models, move, turn and scale them, and bring in your own `.glb` files.
- Light a scene with the sun, lamps and the sky, and change the scene settings.
- Save, work with scenes, add a game camera and play.
