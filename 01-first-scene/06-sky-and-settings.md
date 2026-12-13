# Sky and scene settings

The sky is more than a background: okapi also lights the scene with it, so a blue noon sky gives soft blue light from above and a sunset sky gives warm light. In this lesson you put a real sky into your scene and meet the scene settings.

## Open the scene settings

1. Click the **Settings** button (the gear) at the top right of the Scene view.
2. Click **Scene settings**.

The Inspector now shows the settings of the whole scene instead of one object. The **Scene settings** card at the top has the sky:

- **Sky**: the picture of the sky. The new scene has a plain neutral one.
- **Light intensity**: how strongly the sky lights the scene.
- **Sky brightness**: how bright the sky looks in the background, without changing the light.
- **Rotation**: turns the sky. **Y** spins it around you, so you can put the bright side of the sky where you want it.

## Get a sky picture

A sky is made from a **panorama**: one picture that shows all around you, twice as wide as it is high. **HDR** and **EXR** panoramas work best because they hold the real brightness of the sun and the sky; PNG and JPG panoramas work too.

The easiest place to get one is Poly Haven, a free library of skies:

1. Open **Services > Polyhaven Assets**.
2. Stay on **HDRIs**, pick a sky you like and click **Download**. A 2K one is plenty to start with.

The sky file is saved into your project, and you see it in **Files**. You can also drag any panorama you have from Explorer into **Files**.

## Use it as the sky

1. In **Scene settings**, click the **Sky** picture. The **Select sky** window opens and lists the pictures of your project.
2. Click your panorama.

![The Select sky window over the scene settings](images/select-sky.jpg)

okapi turns the picture into a sky and its light, which takes a few seconds; a progress bar shows under **Sky** meanwhile. Then the Scene view shows your new sky, and the models are lit by it.

![The okapi under a summer sky](images/sky-result.jpg)

If the scene looks too bright or too dark, change **Light intensity** (try `8000` to `30000`) and the sun's **Intensity** until it looks right. **Default sky** in the **Select sky** window goes back to the editor's own sky.

## Fog

Under **Look** further down are the settings that change the look of the whole picture. Open **Fog** and set **Enabled** to yes. Things fade into the fog colour between **Start** and **End**, in metres from the camera.

![The scene with fog turned on](images/fog.jpg)

> **Tip:** Fog also covers the sky picture completely, however far away you put **End**. It works best with a plain sky and a fog **Color** close to the sky's own colour, for a misty morning or a dark night.

The **Look** card has much more, such as colour grading, film grain and a retro style. The second module, Materials and looks, comes back to it.

In the next lesson you save your work and play the scene.
