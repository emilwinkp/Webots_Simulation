import os
import launch
from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
from webots_ros2_driver.webots_launcher import WebotsLauncher
from webots_ros2_driver.webots_controller import WebotsController

def generate_launch_description():
    package_dir = get_package_share_directory('my_package')
    world_path = os.path.join(package_dir, 'worlds', 'my_world.wbt')
    xacro_path = os.path.join(package_dir, 'urdf', 'TMR2025', 'FRIDA.urdf.xacro')
    ros2_control_params = os.path.join(package_dir, 'resource', 'ros2_control.yml')

    # 1. Launcher corregido
    webots = WebotsLauncher(
        world=world_path,
        mode='realtime',
        ros2_supervisor=True  # Esto asegura que el supervisor de la imagen 2 esté activo
    )

    # 2. Driver
    frida_driver = WebotsController(
        robot_name='FRIDA',
        parameters=[
            {'robot_description': xacro_path, 'use_sim_time': True},
            ros2_control_params
        ]
    )
    
    # Nodo para cargar el joint_state_broadcaster (indispensable para ver el robot en RViz)
    joint_state_broadcaster_spawner = Node(
    	package='controller_manager',
    	executable='spawner',
    	arguments=['joint_state_broadcaster'],
	)

    # Nodo para cargar tu controlador de posición
    # CAMBIA 'joint1_position_controller' por el nombre que pusiste en tu ros2_control.yml
    frida_arm_controller_spawner = Node(
    	package='controller_manager',
    	executable='spawner',
    	arguments=['joint1_position_controller'],
	)

	
    return LaunchDescription([
        webots,
        frida_driver,
        joint_state_broadcaster_spawner,
    	frida_arm_controller_spawner,
        # Evento para cerrar todo al salir
        launch.actions.RegisterEventHandler(
            event_handler=launch.event_handlers.OnProcessExit(
                target_action=webots,
                on_exit=[launch.actions.EmitEvent(event=launch.events.Shutdown())],
            )
        )
    ])
