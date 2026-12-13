# Add objects and models

Everything in a scene is an **object**: a model, a light, a camera, a piece of the screen UI. In this lesson you add a built-in model and a cube, move them around, and bring in a model of your own.

## Add the okapi

1. Press `Esc` so nothing is selected. A new object goes inside the selected one, so start with nothing selected.
2. Click the **+** button at the top of the Hierarchy (or right-click an empty part of the Hierarchy). The **Create** menu opens.
3. Point at **Primitive** and click **Okapi**.

![The Create menu with Primitive open: Cube, Plane and Okapi](images/create-primitive.jpg)

The okapi stands in the middle of the plane, and it is selected. The Hierarchy shows the new object with its model file (`okapi-forest.glb`) on the right. Its first name is not a useful one, so give it a better one now.

## Rename it

With the okapi selected, click its row in the Hierarchy and press `F2` (or click the name at the top of the Inspector), type `Okapi` and press `Enter`. Good names make a big scene easy to find your way in.

## Move, turn and scale

Press `W` for the **Move** tool and drag one of the arrows in the Scene view. The object slides along that axis only. Drag the small square between two arrows to move it on a flat plane.

Press `E` for **Rotate** and drag a ring to turn it, and `R` for **Scale** to resize it. Hold `Ctrl` while you drag to snap to steps.

You can also type exact numbers in the **Transform** card of the Inspector:

- **Position**: where the object is, in metres. Y is up.
- **Rotation**: how it is turned, in degrees around each axis.
- **Scale**: its size. 1 is the size of the model as it was made.

Click into a field and type a number, or drag on its **X**, **Y** or **Z** letter to change it with the mouse. The arrow at the end of **Position** and **Rotation** puts them back to 0, and the lock at the end of **Scale** keeps its three numbers together.

## Add a cube

1. Press `Esc`, then **+ > Primitive > Cube**.
2. Rename it `Crate`.
3. In **Transform**, set **Position** to `-2`, `0`, `0.5` and **Rotation** Y to `20`.

![The cube moved to the side, with its Transform in the Inspector](images/inspector-transform.jpg)

To copy an object, select it and press `Ctrl+D`. To delete it, press `Delete`. If you make a mistake, `Ctrl+Z` undoes it and `Ctrl+Y` redoes it.

## Bring in your own model

okapi reads 3D models as **.glb** files (glTF). You can make them in Blender or download them from model sites.

1. In the **Files** panel, right-click an empty part of the **Assets** area and click **Import File…**. Pick your `.glb` file. You can also drag the file from Explorer straight onto the Assets area.
2. The file is copied into the folder that is open in Files.
3. Drag it from Files into the **Scene view**. The model lands on the surface under the mouse pointer.

![The Files panel's menu: Create, Import File… and Show in Explorer](images/files-import.jpg)

> **Tip:** **Services > Sketchfab Assets** lets you search and download ready-made models without leaving okapi. It asks for your Sketchfab API key the first time (you find it in your Sketchfab account settings). Each model there has its own licence: check it before you use the model in a game you share.

## Objects inside objects

Drag an object onto another one in the Hierarchy to put it inside. The inner object (the child) then moves, turns and scales with the outer one (the parent). A model already works like this: click the small arrow next to **Okapi** in the Hierarchy to see the parts of its file.

In the next lesson you light your scene.
