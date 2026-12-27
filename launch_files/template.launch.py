import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.substitutions import LaunchConfiguration, Command
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch_ros.actions import Node

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, RegisterEventHandler
from launch.conditions import IfCondition, UnlessCondition
from launch.event_handlers import OnProcessExit
from launch.substitutions import Command, FindExecutable, PathJoinSubstitution, LaunchConfiguration
from launch.launch_description_sources import PythonLaunchDescriptionSource

from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare

import xacro


PACKAGE = "my_package"

ARGUMENTS = [
    DeclareLaunchArgument(
        "use_sim_time",
        default_value="false",
        description="Whether or not to use sim time. Defaults to false",
    ),
    DeclareLaunchArgument(
        "param_with_choices",
        default_value="false",
        choices=["true", "false"],
        description="Example of a launch params",
    ),
    DeclareLaunchArgument(
        "My_Param",
        default_value="Hello World",
        description="Example of a launch params",
    ),
    DeclareLaunchArgument(
        "params_file",
        default_value=os.path.join(get_package_share_directory('joystick_driver'),'config','joystick.yaml'),
        description="The path to the YAML config file."
    )
]


def generate_launch_description():

    # Initialize Arguments
    use_sim_time = LaunchConfiguration("use_sim_time")
    my_param = LaunchConfiguration("My_Param")
    params_file = LaunchConfiguration("params_file")

    # YAML Params
    my_params = PathJoinSubstitution(
        [
            FindPackageShare(PACKAGE),
            "config",
            "my_params.yaml",
        ]
    )

    # parameters are ROS PARAMETERS
    # arguments are CLI ARGUMENTS
    my_node = Node( 
        package="my_package",
        executable="my_node",
        parameters=[
            my_params,
            {
                "param1": "hello world!",
                "param2": 324,
                "param3": True
            }
        ],
        remappings=[
            ("~/robot_description", "/robot_description"),
        ],
        arguments=[
            "-file", "my_file.txt",
            "-enable_something"
        ]
    )

    my_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(get_package_share_directory(PACKAGE), "launch", "my_launch.launch.py")),
        launch_arguments={
            "my_param": "Hello World!",
            "params_file": os.path.join(get_package_share_directory(PACKAGE),'config','joystick.yaml')
        }.items(),
        condition="true"
    )

    # If you want to use a LaunchConfiguration, use this
    # condition=IfCondition(my_launch_param)

    # If you want multiple conditions, use this
    # condition=IfCondition(
    #     PythonExpression(["'", bool_param_1, "' == 'false' and '", bool_param_2, "' == 'true'"])
    # ),

    nodes = [
        my_node,
        my_launch
    ]

    return LaunchDescription(ARGUMENTS + nodes)
