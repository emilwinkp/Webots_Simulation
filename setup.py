from setuptools import find_packages, setup
from glob import glob
import os

package_name = 'my_package'

# Lista inicial de archivos de datos
data_files = [
    ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
    ('share/' + package_name, ['package.xml']),
    ('share/' + package_name + '/launch', ['launch/robot_launch.py']),
    ('share/' + package_name + '/worlds', ['worlds/my_world.wbt']),
    ('share/' + package_name + '/resource', ['resource/my_robot.urdf', 'resource/ros2_control.yml']),
    # CORRECCIÓN: Se añadió el paréntesis de cierre que faltaba al final
    (os.path.join('share', package_name, 'protos'), glob('protos/*.proto')),
    (os.path.join('share', package_name, 'urdf/meshes/TMR2025/meshes_simplified'), glob('urdf/meshes/TMR2025/meshes_simplified/*.STL')),
]

# Función para incluir automáticamente toda la carpeta urdf manteniendo su estructura
def package_files(directory):
    paths = []
    for (path, directories, filenames) in os.walk(directory):
        for filename in filenames:
            # Crea la ruta de instalación respetando la subcarpeta (TMR2025, meshes, etc.)
            install_dir = os.path.join('share', package_name, path)
            paths.append((install_dir, [os.path.join(path, filename)]))
    return paths

# Añadimos los archivos de la carpeta urdf (Xacros, STLs, etc.)
data_files.extend(package_files('urdf'))

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']), # Mejorado para detectar subpaquetes
    data_files=data_files,
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='emil',
    maintainer_email='emil.winklerp@gmail.com',
    description='Control de robot FRIDA en Webots',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'my_robot_driver = my_package.my_robot_driver:main'
        ],
    },
)
