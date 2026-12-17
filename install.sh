#!/usr/bin/env bash
set -eo pipefail
cd "$(dirname "$(realpath "$0")")"
source /etc/os-release
if [[ "$ID" != ubuntu || "$VERSION_ID" != 22.04 ]]; then
  echo 'Native installation requires Ubuntu 22.04. Use run_docker.sh on other Linux distributions.' >&2; exit 1
fi
sudo apt-get update
sudo apt-get install -y curl ca-certificates software-properties-common
sudo add-apt-repository -y universe
if ! apt-cache show ros-humble-ros-base >/dev/null 2>&1; then
  version=$(curl -fsSL https://api.github.com/repos/ros-infrastructure/ros-apt-source/releases/latest | python3 -c 'import json,sys; print(json.load(sys.stdin)["tag_name"])')
  tmp=$(mktemp -d)
  curl -fsSL "https://github.com/ros-infrastructure/ros-apt-source/releases/download/${version}/ros2-apt-source_${version}.jammy_all.deb" -o "$tmp/ros.deb"
  sudo dpkg -i "$tmp/ros.deb"
  rm -rf "$tmp"
fi
sudo apt-get update
sudo apt-get install -y ros-humble-ros-base ros-humble-turtlebot3-gazebo ros-humble-turtlebot3 ros-humble-cv-bridge python3-opencv python3-colcon-common-extensions python3-pytest
source /opt/ros/humble/setup.bash
python3 -c 'import cv2; assert hasattr(cv2.aruco,"detectMarkers")'
colcon build --symlink-install
source install/setup.bash
ros2 run robot_interface marker
