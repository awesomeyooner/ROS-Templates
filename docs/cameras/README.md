# Cameras in ROS2

This will be the homepage for all (well, most) things camera / image related!

| Guide | Description |
| --- | --- |
| [Calibration](docs/Calibrating-Cameras.md) | For calibrating cameras to publish `camera_info` |
| [Image Rectification](docs/Image-Rectification.md) | For publishing a "normal" / undistored image for proper geometry |
| [Using OAK-D](docs/Using-OakD.md) | For getting started with using Luxonis OAK-D cameras |


Most of the sections in this guide will be using the [image_pipeline](https://github.com/ros-perception/image_pipeline) GitHub Repo, which can be installed with 

```bash
sudo apt install -y ros-$ROS_DISTRO-image-pipeline
```