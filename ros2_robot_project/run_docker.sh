#!/usr/bin/env bash
set -e

VIDEO_DEV="${1:-/dev/video1}"
IMAGE_NAME="ros2_robot_project"

xhost +local:docker

docker build -t "$IMAGE_NAME" .

DEVICE_ARGS=""
for dev in /dev/video*; do
  if [ -e "$dev" ]; then
    DEVICE_ARGS="$DEVICE_ARGS --device=$dev:$dev"
  fi
done

docker run -it --rm \
  --net=host \
  --privileged \
  -e DISPLAY="$DISPLAY" \
  -e QT_X11_NO_MITSHM=1 \
  -e GDK_BACKEND=x11 \
  -e LIBGL_ALWAYS_SOFTWARE=1 \
  -e NO_AT_BRIDGE=1 \
  -e ROS_DOMAIN_ID=42 \
  -v /tmp/.X11-unix:/tmp/.X11-unix:rw \
  $DEVICE_ARGS \
  "$IMAGE_NAME" bash run.sh "$VIDEO_DEV"

xhost -local:docker
