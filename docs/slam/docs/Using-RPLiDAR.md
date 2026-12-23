# Using RPLiDAR

This example will be using RPLiDAR A1M8 R6

![rplidar](pics/rplidar.jpg)

## Setup

We'll be using the official driver [https://github.com/slamtec/rplidar_ros](https://github.com/slamtec/rplidar_ros)

```bash
sudo apt install -y ros-$ROS_DISTRO-rplidar-ros
```

## Launching

You can use the launch files given in the package

This will just launch the driver

```bash
ros2 launch rplidar_ros rplidar.launch.py
```

Launch driver + RViz

```bash
ros2 launch rplidar_ros view_rplidar.launch.py
```