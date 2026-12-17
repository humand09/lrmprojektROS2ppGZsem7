#!/usr/bin/env bash
set -eo pipefail
cd "$(dirname "$(realpath "$0")")"
source /opt/ros/humble/setup.bash
export GAZEBO_MODEL_PATH=/usr/share/gazebo-11/models:${GAZEBO_MODEL_PATH}
source install/setup.bash
export ROS_DOMAIN_ID=${ROS_DOMAIN_ID:-42}
export GAZEBO_MODEL_DATABASE_URI=''
exec ros2 launch robot_interface demo.launch.py device:="${1:-/dev/video1}"
