# Calibrating Cameras

The camera calibration software in this guide is from the [image_pipeline](https://github.com/ros-perception/image_pipeline) repo

The documentation is under [camera_calibration](https://github.com/ros-perception/image_pipeline/tree/rolling/camera_calibration)

For Turtlebot4, you can keep the camera on the robot and just pick it up.

Please download this image, which you can find in this repo in `docs/pics/check-108.png` or [here](https://github.com/ros-perception/image_pipeline/blob/rolling/camera_calibration/doc/images/check-108.png)

![checkerboard](pics/check-108.png)

You can print it, but I find that using a large monitor works really well!

At the MURO Lab, use this HDMI cable 

![hdmi](pics/hdmi.png)

![monitor-grid](pics/monitor-grid.png)

This board is $9 \times 7$ squares, or $8 \times 6$ vertices. 

You'll need to know the size of each square in meters

I recommend measuring the grid long ways from the leftmost edge to the rightmost edge, then divide by the number of squares, so $9$

$$\text{length} = \frac{\text{total length}}{9 \text{ squares}}$$

## Calibration Process

More documentation on calibration can be found on the [GitHub](https://github.com/ros-perception/image_pipeline/tree/rolling/camera_calibration)

Once you know the size of each square, run the calibration node.

I like to use a bash script

> **NOTE** `--size` is the *vertices*, not the number of squares

In this example, the image topic is at `/oakd/left/image_raw`
```bash
#!/bin/bash

# In my case, the total length was 0.28m for 9 squares
# 0.28m / 9
SIZE_M=0.03111111111

NAMESPACE="/oakd/left"
CAMERA_NAME="my_camera"

ros2 run camera_calibration cameracalibrator \
    --size 8x6 --square ${SIZE_M} --camera_name ${CAMERA_NAME} \
    --ros-args \
    -r image:=${NAMESPACE}/image_raw \
    -r camera/set_camera_info:=${NAMESPACE}/set_camera_info
```

Change `NAMESPACE` and `CAMERA_NAME` accordingly. If you are calibrating for OAK-D and want to use the left camera, pass in `/left` or `/right` for right

To check if your camera driver supports `set_camera_info`, run

```bash
ros2 service list | grep set_camera_info
```

If your camera driver doesn't support it, you may exclude that line 

Before you start, make sure your camera driver is running and publishing the image topics

If you're using an OAK-D, follow this [guide](Using-OAKD.md)

When you run the script, a GUI will open. 

You'll see two sliders, one for choosing the camera type and the other for the scale.

![calibration-initial-screen](pics/calibration-initial-screen.png)

| Slider | Description |
| --- | --- |
| `Camera Type` | This will differentiate between `pinhole` cameras and `fisheye` cameras. Most monochrome cameras are pinhole, while RGB cameras are usually fisheye. Please look up your model, but for the OAKD, leave it at `pinhole` |
| `scale` | When you rectify the raw image, you could either crop out the poor pixels or draw a black border so that all pixels from the original image are visible.

Here's an example of what `scale = 1.0` does

![rectify](pics/rectify.png)

For most use cases, have `Camera Type = 0.0 (pinhole)` and `scale = 0.0`

I find it easier to just hold the robot instead of taking off the camera. Make sure to hold with two hands!

![holding-turtlebot](pics/holding-turtlebot.png)

Move the robot around while keeping the checkerboard in view.

The following bars will indicate how sufficient the input images are so far

| Feedback | Description | How to Calibrate |
| --- | --- | --- |
| `X` | Number of images where the checkerboard is displaced horizontally | Move the robot / camera side to side |
| `Y` | Number of images where the checkerboard is displaced vertically | Move the robot / camera up and down |
| `Size` | Number of images where the the checkerboard is small / far and also large / close | Get images of the checkerboard close up and far away |
| `Skew` | Number of images where the checkerboard is angled (not facing straight at the camera) | Rotate the robot across all axes (Roll, Pitch, and Yaw) |

Try your best to do all of these at the same time, so like for `Skew`, try to get images of the checkerboard at an angle but also go up close and far away

Try your best to also get all green bars

Once you're done, you should see the `CALIBRATE` button goes green

![calibrate-button](pics/calibrate-button.png)

Click on it to run the calibration algorithm. The GUI WON'T RESPOND FOR A BIT, but please don't close it! It'll be good after a few minutes

Once it's done, you should see this screen

![calibration-done](pics/calibration-done.png)

`SAVE` will save the files as a `tar.gz` at `/tmp/calibrationdata.tar.gz`

`COMMIT` will send these parameters to your camera driver using `~/set_camera_info`

Move it to your working directory and unpack it with

```bash
cp /tmp/calibrationdata.tar.gz .
```

```bash
mkdir calibrationdata && tar -xzvf calibrationdata.tar.gz -C calibrationdata
```

Once you've done either, you can close the GUI and stop the node with `Ctrl + C`

## Using Calibration Data

Assuming you have the `calibrationdata/` folder do the following to use it

You really just need the `ost.yaml` file, it should look something like this

```yaml
image_width: 1280
image_height: 720
camera_name: my_camera
camera_matrix:
  rows: 3
  cols: 3
  data: [794.72773,   0.     , 646.98153,
           0.     , 793.3272 , 348.50973,
           0.     ,   0.     ,   1.     ]
distortion_model: plumb_bob
distortion_coefficients:
  rows: 1
  cols: 5
  data: [0.047420, -0.135525, 0.000411, -0.002186, 0.000000]
rectification_matrix:
  rows: 3
  cols: 3
  data: [1., 0., 0.,
         0., 1., 0.,
         0., 0., 1.]
projection_matrix:
  rows: 3
  cols: 4
  data: [768.63507,   0.     , 643.71875,   0.     ,
           0.     , 795.66675, 348.14814,   0.     ,
           0.     ,   0.     ,   1.     ,   0.     ]
```

If you didn't pass in `--camera_name` into the `ros2 run`, then the default name will be `narrow_stereo`

And you're done calibrating! 

Usage will depend on what camera driver you're using, but if you're using OAK-D do this

Under each camera, add

```yaml
left:
  i_publish_topic: true
  i_resolution: '720P'
  i_calibration_file: 'file:///home/ubuntu/left_info.yaml'
```
