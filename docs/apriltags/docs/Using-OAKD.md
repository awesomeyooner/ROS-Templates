# Using OAK-D

On Turtlebot4, OAK-D will be launched by default by the `turtlebot4.service`, so to use your own params and launch, stop the service

```bash
sudo systemctl stop turtlebot4
```

To launch with your own parameters, first copy the default params

```bash
cp $(ros2 pkg prefix turtlebot4_bringup)/share/turtlebot4_bringup/config/oakd_pro.yaml ./oakd_params.yaml
```

A full breakdown of the parameters is [here](https://docs.luxonis.com/software-v3/depthai/ros/parameters)

## Enabling Left and Right Cameras

Edit your copied params file and change `i_pipeline_type` to `RGBStereo

```yaml
i_pipeline_type: RGBStereo
```

Then add new entries for the left and right cameras

The resolution will depend on your OAK-D model

```yaml
left:
  i_publish_topic: true
  i_resolution: '720P'
right:
  i_publish-topic: true
  i_resolution: '720P'
```

Here is an example of what I have

```yaml
/oakd:
  ros__parameters:
    camera:
      i_enable_imu: false
      i_enable_ir: false
      i_floodlight_brightness: 0
      i_laser_dot_brightness: 100
      i_nn_type: none
      i_pipeline_type: RGBStereo
      i_usb_speed: SUPER_PLUS
    rgb:
      i_board_socket_id: 0
      i_fps: 30.0
      i_height: 720
      i_interleaved: false
      i_max_q_size: 10
      i_preview_size: 250
      i_enable_preview: true
      i_low_bandwidth: true
      i_keep_preview_aspect_ratio: true
      i_publish_topic: false
      i_resolution: '1080'
      i_width: 1280
    left:
      i_publish_topic: true
      i_resolution: '720P'
    right:
      i_publish-topic: true
      i_resolution: '720P'
    use_sim_time: false
```

You can launch the driver using

Make sure to change the path to your params file

```bash
ros2 launch turtlebot4_bringup oakd.launch.py params_file:=./oakd_params.yaml
```

## Adding Calibration Data

Assuming you've followed this [guide](Calibrating-Cameras.md) to calibrate your cameras, add the following lines to your params file

Under each camera, add

```yaml
left:
  i_publish_topic: true
  i_resolution: '720P'
  i_calibration_file: 'file:///home/ubuntu/left_info.yaml'
```

## Changing Parameters

If you want to change the parameters so they load between reboots, modify the actual `.yaml` file 

> **NOTE** If you run `sudo apt upgrade`, your files will be overwritten

The file is located at `/opt/ros/humble/share/turtlebot4_bringup/config/`

### Make a backup

```bash
sudo cp $(ros2 pkg prefix turtlebot4_bringup)/share/turtlebot4_bringup/config/oakd_pro.yaml $(ros2 pkg prefix turtlebot4_bringup)/share/turtlebot4_bringup/config/oakd_pro.yaml.bak
```

### Modify the file

Use whatever editor you'd like

```bash
sudo vim $(ros2 pkg prefix turtlebot4_bringup)/share/turtlebot4_bringup/config/oakd_pro.yaml
```

Then boom you're done!