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