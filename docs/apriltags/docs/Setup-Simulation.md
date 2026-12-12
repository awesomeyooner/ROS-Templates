# Setup for Simulation

## Getting Apriltag Models

Clone this [https://github.com/rickarmstrong/gazebo_apriltag.git](https://github.com/rickarmstrong/gazebo_apriltag.git)

```bash
git clone https://github.com/rickarmstrong/gazebo_apriltag.git && cd gazebo_apriltag && git submodule update --init --recursive
```

You'll need OpenCV installed

```bash
pip install opencv-python
```

Then run the generation script

```bash
python3 generate.py
```

The models are located in `gazebo_apriltag/models`

When using Docker, you can place the repo where your `run.sh` file is

Add this line to the `docker run` part

```bash
--volume "$(dirname "$(realpath "$0")")/gazebo_apriltag/models":"/tmp/models" \
```

Assuming your apriltags are in `/tmp/models`, add this path so that Gazebo can see it using

```bash
export GZ_SIM_RESOURCE_PATH=$GZ_SIM_RESOURCE_PATH:/tmp/models
```

Assuming you're using `maze` world, you can spawn 3 apriltags using this script (have the sim running first)

```bash
#!/bin/bash

ros2 run ros_gz_sim create \
    -name tag36_11_00000 \
    -file /tmp/models/Apriltag36_11_00000/model.sdf \
    -allow_renaming \
    -x 0.0 -y 1.0 -z 0.5 \
    -R 1.57 -P 0.0 -Y 0.0

ros2 run ros_gz_sim create \
    -name tag36_11_00001 \
    -file /tmp/models/Apriltag36_11_00001/model.sdf \
    -allow_renaming \
    -x 0.5 -y 1.0 -z 0.5 \
    -R 1.57 -P 0.0 -Y 0.0

ros2 run ros_gz_sim create \
    -name tag36_11_00002 \
    -file /tmp/models/Apriltag36_11_00002/model.sdf \
    -allow_renaming \
    -x -0.5 -y 1.0 -z 0.5 \
    -R 1.57 -P 0.0 -Y 0.0
```

![apriltag-sim](./pics/apriltag-sim.png)

```bash
sudo vim /opt/ros/humble/share/turtlebot4_description/urdf/sensors/oakd.urdf.xacro
```
