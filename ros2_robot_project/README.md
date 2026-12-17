# ROS 2 Robot Interface

Projekt dydaktyczny: TurtleBot3 Burger w Gazebo Classic, ROS 2 Humble, Ubuntu 22.04 Desktop (amd64). Wymagane połączenie internetowe, sudo, graficzna sesja X11/XWayland, zalecane 8 GB RAM. Kamera USB lub laptopa jest wymagana do demonstracji ArUco.

## Instalacja i uruchomienie

```bash
bash setup.sh
```

Oddzielnie: `bash install.sh`, następnie `bash run.sh`. Inna kamera: `bash run.sh /dev/video2`. Instalacja tworzy `aruco_0.png` do wydrukowania lub wyświetlenia na telefonie. Docker: z zainstalowanym Docker Engine i xhost uruchom `bash run_docker.sh`. Marker w Dockerze można wygenerować poleceniem `docker run --rm -v "$PWD:/out" robot-interface:humble bash -c 'source /opt/ros/humble/setup.bash; source /workspace/install/setup.bash; cd /out; ros2 run robot_interface marker'`.

## Sterowanie

M: mysz. Kliknięcie nad linią środkową powoduje jazdę do przodu przez sekundę, pod linią — do tyłu. A: ArUco, słownik DICT_4X4_50, ID 0. Marker nad/pod linią steruje ruchem ciągłym; strefa neutralna ±20 pikseli, brak markera lub świeżego obrazu zatrzymuje robota. Spacja lub prawy przycisk myszy: stop i powrót do trybu myszy. Q/Esc: zakończenie całej aplikacji. Prędkość 0,12 m/s. Projekt przeznaczony do symulacji, nie do bezpośredniego sterowania fizycznym robotem.

## Architektura

`camera_driver` (własny node OpenCV/V4L2) → `/camera/image_raw` (`sensor_msgs/Image`, QoS sensor data) → `robot_controller` (własny node, GUI i ArUco) → `/cmd_vel` (`geometry_msgs/Twist`) → sterownik różnicowy TurtleBot3 w Gazebo. Launch uruchamia wszystkie komponenty. Bez kamery działa tryb myszy na szarym tle; nie jest to demonstracja ArUco.

## Testy

`PYTHONPATH=src/robot_interface python3 -m pytest src/robot_interface/test` sprawdza klasyfikację położenia. Test integracyjny: zobacz instructions.txt. Nie uruchamiano Gazebo ani kamery w środowisku przygotowania archiwum.

## Źródła

- https://docs.ros.org/en/humble/Installation/Ubuntu-Install-Debs.html
- https://emanual.robotis.com/docs/en/platform/turtlebot3/simulation/
- https://docs.opencv.org/4.5.5/d5/dae/tutorial_aruco_detection.html
- https://github.com/ros-infrastructure/ros-apt-source

## Repozytorium

Uzupełnij dane maintainer w package.xml. Utwórz publiczne repozytorium GitHub, dodaj kod i dokumentację, wykonaj rzeczywiste commity każdego autora. Nie przypisuj autorstwa osobom, które nie wykonały zmian. Instrukcja w instructions.txt.
