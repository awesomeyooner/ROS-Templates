#!/bin/bash

NAMESPACE="/cabrillo"
BASE_PATH="${NAMESPACE}/oakd/rgb/preview"

ros2 run image_proc rectify_node --ros-args \
    -r image:=${BASE_PATH}/image_raw \
    -r camera_info:=${BASE_PATH}/camera_info \
    -r image_rect:=${BASE_PATH}/image_rect