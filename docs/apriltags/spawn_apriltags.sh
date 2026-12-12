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