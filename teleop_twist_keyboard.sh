#!/bin/bash

NAMESPACE="/diff_drive_controller"
STAMPED="true"
FRAME_ID="base_link"

ros2 run teleop_twist_keyboard \
    teleop_twist_keyboard \
    --ros-args -r /cmd_vel:=${NAMESPACE}/cmd_vel \
    -p stamped:=${STAMPED} -p frame_id:=${FRAME_ID}