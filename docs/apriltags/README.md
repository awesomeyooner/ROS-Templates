# Apriltags

Guide for using Apriltags in ROS 2

![detection-running](docs/pics/detection-running.png)

## Setup

### Installing Detector

First install the [`image_pipeline`](https://github.com/ros-perception/image_pipeline/tree/humble)

```bash
sudo apt update && sudo apt install -y ros-$ROS_DISTRO-apriltag ros-$ROS_DISTRO-image-pipeline
```

Then clone the Apriltag Msgs and Detector repos

**`~/ros2_ws/src`**
```bash
git clone https://github.com/christianrauch/apriltag_msgs.git && git clone https://github.com/christianrauch/apriltag_ros.git
```

**`~/ros2_ws`**
```bash
colcon build --symlink-install
```

If you get errors about `No module named "em"`, then run this

```bash
pip install empy==3.3.4 catkin_pkg lark
```

### Camera Calibration

All cameras are different, even the same models.

To account for these differences, we must calibrate each camera we use.

To do so, please follow this [guide](../cameras/docs/Calibrating-Cameras.md)

### Simulation

If you would like to use Apriltags in Gazebo, please follow this [guide](docs/Setup-Simulation.md)!

### Tag Size

The `size` parameter is defined as the length of the black border in meters

![tag-size](docs/pics/tag-size.png)

## Usage

### `image_proc`

```bash
#!/bin/bash

NAMESPACE="/cabrillo"
BASE_PATH="/oakd/rgb/preview"

ros2 run image_proc rectify_node --ros-args \
    -r image:=${NAMESPACE}${BASE_PATH}/image_raw \
    -r camera_info:=${NAMESPACE}${BASE_PATH}/camera_info \
    -r image_rect:=${NAMESPACE}${BASE_PATH}/image_rect
```

### `apriltag_ros`

```bash
#!/bin/bash

NAMESPACE="/cabrillo"
BASE_PATH="${NAMESPACE}/oakd/rgb/preview"

source install/setup.bash

ros2 run apriltag_ros apriltag_node --ros-args \
    -r image_rect:=${BASE_PATH}/image_rect \
    -r camera_info:=${BASE_PATH}/camera_info \
    -r /tf:=${NAMESPACE}/tf \
    -r /tf_static:=${NAMESPACE}/tf_static \
    --params-file /home/ros/ros2_ws/apriltag.yaml
```

```yaml
apriltag:
  ros__parameters:
    use_sim_time: true
    # setup (defaults)
    image_transport: raw  # image format: "raw" or "compressed"
    family: 36h11         # tag family name: 16h5, 25h9, 36h11
    size: 0.16             # default tag edge size in meter
    profile: false        # print profiling information to stdout

    # tuning of detection (defaults)
    max_hamming: 0        # maximum allowed hamming distance (corrected bits)
    detector:
      threads: 1          # number of threads
      decimate: 2.0       # decimate resolution for quad detection
      blur: 0.0           # sigma of Gaussian blur for quad detection
      refine: true           # snap to strong gradients
      sharpening: 0.25    # sharpening of decoded images
      debug: false            # write additional debugging images to current working directory

    pose_estimation_method: "pnp" # method for estimating the tag pose

    # (optional) list of tags
    # If defined, 'frames' and 'sizes' must have the same length as 'ids'.
    # tag:
    #   ids:    [<id1>, <id2>, ...]         # tag IDs for which to publish transform
    #   frames: [<frame1>, <frame2>, ...]   # frame names
    #   sizes:  [<size1>, <size1>, ...]     # tag-specific edge size, overrides the default 'size'
```