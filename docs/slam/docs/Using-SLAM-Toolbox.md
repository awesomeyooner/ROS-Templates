# Using SLAM Toolbox

SLAM Toolbox is a package that allows you to perform 2D SLAM

## Contents

- [Install](#install)
- [Terminology](#terminology)
- [Usage](#usage)
    - [YAML Paramters](#yaml-parameters)
    - [Map Files](#map-files)
        - [Saving Occupancy Grid](#saving-occupancy-grid)
        - [Saving PoseGraph Data](#saving-posegraph-data)
        - [Resetting Map Data](#resetting-map-data)


## Install

```bash
sudo apt install -y ros-$ROS_DISTRO-slam-toolbox
```

## Terminology

| Sync Mode | Description |
| --- | --- |
| `Sync` | Tries to use all the scan messages given, but may lag behind. Messages will be dropped when it lags too much. Better for **small** maps |
| `Async` | Prioritizes using the most recent scan message rather than using all, so it will drop some messages if they're coming too fast. Better for **large** maps |

| Online Mode | Description |
| --- | --- |
| `Online` | Uses live LiDAR data from the scan topic and TF topic |
| `Offline` | Uses ROS Bags / prerecorded data |

| Mapping Mode | Description |
| --- | --- |
| `mapping` | Generates and updates a map whilst also localizing
| `localization` | Only localizes using a given map, and will not update it

## Usage

**Contents**
- [YAML Paramters](#yaml-parameters)
    - [Map Files](#map-files)
        - [Saving Occupancy Grid](#saving-occupancy-grid)
        - [Saving PoseGraph Data](#saving-posegraph-data)

### YAML Parameters

You can find the default params in `/opt/ros/<distro>/share/slam_toolbox/config`

```bash
cd /opt/ros/$ROS_DISTRO/share/slam_toolbox/config
```

You'll probably either use

`mapper_params_online_async.yaml`

or

`mapper_params_online_sync.yaml`

The main things you really need to change are the parameters under `ROS Parameters`

```yaml
odom_frame: odom
map_frame: map
base_frame: base_footprint
scan_topic: /scan
use_map_saver: true
mode: mapping # localization
```

and also change these to your specific LiDAR, this is for RPLiDAR A1

```yaml
min_laser_range: 0.0 #for rastering images
max_laser_range: 12.0 #for rastering images
```

### Map Files

If you have a premapped map file, load it using

```yaml
map_file_name: test_steve
map_start_at_dock: true
# map_start_pose: [0.0, 0.0, 0.0]

# map_file_name: "/home/ubuntu/ros2_ws/install/robot_bringup/share/robot_bringup/maps/maze"
```

For `map_file_name`, don't include the extension.

> **NOTE** `slam_toolbox` will look for `map_file_name`  in the CWD you called `ros2 launch` or `ros2 run` in. You can also just make it absolute

#### Saving Occupancy Grid

This will save a `.pgm` and `.yaml` file for the map to be used later, but the map cannot be updated further. This is used for `nav2`

> **NOTE** When you run these commands, the output will appear in the `ros2_ws` that you ran `slam_toolbox` in, so if you're running on an IRL robot it'll appear on the robot

```bash
# Verify that the service exists
$ ros2 service list | grep save_map

# Call the service. You might need to change the service path
$ ros2 service call /slam_toolbox/save_map slam_toolbox/srv/SaveMap "name: {data: 'my_map_data'}"
```

The next command will save the Occupancy Grid data to your actual PC that you execute this line from, doesn't necessarily have to be the robot!

```bash
# Change the map topic if needed! Defaults to /map if omitted
$ ros2 run nav2_map_server map_saver_cli -f ./my_map -t /cabrillo/map
```

#### Saving PoseGraph data

This will save the actual pose-graph, so you can update the map later using this. It'll output `.posegraph` and `.data` files

> **NOTE** These will appear in the `ros2_ws` that you ran `slam_toolbox` in, so if you're running on an IRL robot it'll appear on the robot

```bash
# Verify that the service exists
$ ros2 service list | grep serialize

# Call the service. You might need to change the service path
$ ros2 service call /slam_toolbox/serialize_map slam_toolbox/srv/SerializePoseGraph "{filename: 'my_map_serialized'}"
```

#### Resetting Map Data

If your map ever gets too broken beyond repair, call the following

```bash
ros2 service call /slam_toolbox/reset slam_toolbox/srv/Reset
```

The service may be different, so use this to check

```bash
ros2 service list
```

### Running Faster

If you find the map updating pretty slowly, update the following parameters

```yaml
# How often the map updates (every 1 second)
map_update_interval: 1.0

# The minimum amount of time (seconds) to wait before processing a new scan
minimum_time_interval: 0.1

# Minimum distance and angle needed to process a new scan
minimum_travel_distance: 0.05
minimum_travel_heading: 0.15
```
