from setuptools import setup
from glob import glob
setup(name='robot_interface', version='1.0.0', packages=['robot_interface'], data_files=[('share/ament_index/resource_index/packages',['resource/robot_interface']),('share/robot_interface',['package.xml']),('share/robot_interface/launch',glob('launch/*.launch.py'))], install_requires=['setuptools'], zip_safe=True, entry_points={'console_scripts':['camera = robot_interface.camera:main','controller = robot_interface.controller:main','marker = robot_interface.marker:main']})
