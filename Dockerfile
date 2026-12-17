FROM ros:humble-ros-base-jammy
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y ros-humble-turtlebot3-gazebo ros-humble-turtlebot3 ros-humble-cv-bridge python3-opencv python3-colcon-common-extensions libgl1-mesa-dri && rm -rf /var/lib/apt/lists/*
WORKDIR /workspace
COPY src src
COPY run.sh .
RUN bash -c 'source /opt/ros/humble/setup.bash && colcon build --symlink-install'
CMD ["bash", "run.sh"]
