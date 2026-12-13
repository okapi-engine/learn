# Light the scene

Light decides how your scene feels: a bright noon, a warm evening, a dark room with one lamp. Your new scene already has two sources of light: the **Sun** object and the **sky** (the next lesson is about the sky). In this lesson you set up the sun and add a lamp of your own.

## The sun

Click **Sun** in the Hierarchy. Its **Sun Light** card shows in the Inspector.

![The Sun selected, with its Sun Light card in the Inspector](images/sun-light.jpg)

The sun lights the whole scene from one direction, like the real sun. Where you put it does not matter, only which way it points:

1. Press `E` for the **Rotate** tool and drag the rings, or type into **Rotation** in **Transform**. **Rotation** X is how high the sun is: `-90` is straight down at noon, `-10` is a low evening sun with long shadows.
2. **Color** sets the colour of the light. Click the swatch to pick one; a soft orange makes an evening.
3. **Intensity** is how strong it is, in lux. The new scene starts at `80000`, a bright sunny day. Try `20000` for a softer light.

**Shadows** turns the sun's shadows on and off, and **Shadow quality** makes them sharper (`2048`, `4096`) at some cost in speed.

## Add a lamp

1. Press `Esc`, then **+ > Light > Point**.

![The Create menu with Light open: Point, Spot, Focused Spot, Directional and Sun](images/create-light.jpg)

2. Rename the new light `Lamp`.
3. Move it next to the okapi, a little above the ground: **Position** `1.2`, `0.8`, `1.2`.
4. In its **Point Light** card set:
   - **Color**: an orange, for example `#ff8c40`.
   - **Falloff**: `8`. This is how far the light reaches, in metres.
   - **Intensity**: `500000`. Point lights are measured in lumens, and outdoors in daylight they need a lot.

![The lamp lights the ground orange around the okapi](images/point-light.jpg)

The sphere around the selected lamp in the Scene view shows how far it reaches.

> **Tip:** A lamp is hard to see in bright daylight, just like in real life. Turn the sun's **Intensity** down to a few thousand to make an evening, and your lamps start to glow.

## The kinds of light

- **Point**: shines in every direction from one spot, like a bulb. Point lights cast no shadows.
- **Spot** and **Focused Spot**: a cone of light, like a torch or a stage light. Turn it with the **Rotate** tool to aim it. A focused spot keeps the same brightness however wide you make its cone.
- **Directional**: light from one direction everywhere, like the sun but without the sun's disc in the sky.
- **Sun**: the directional light with a sun disc and a glow around it. One per scene is enough.

The tick box in the title of a light's card switches the light off without deleting it.

In the next lesson you change the sky and the settings of the whole scene.
