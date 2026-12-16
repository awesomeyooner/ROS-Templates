# Using OAK-D Cameras

This is assuming you're on `jazzy`

## Setup

```bash
sudo apt install -y ros-$ROS_DISTRO-depthai-ros-v3
```

Then give your user access to communicate

```bash
echo 'SUBSYSTEM=="usb", ATTRS{idVendor}=="03e7", MODE="0666"' | sudo tee /etc/udev/rules.d/80-movidius.rules
sudo udevadm control --reload-rules && sudo udevadm trigger
```

If you're using docker, add this to `docker run ...`

```bash
--device-cgroup-rule='c 189:* rmw' \
--volume /dev:/dev \
```

## Usage

You can test wiht

```bash
ros2 launch depthai_ros_driver_v3 driver.launch.py
```