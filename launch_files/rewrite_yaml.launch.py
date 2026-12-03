import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.substitutions import LaunchConfiguration, Command
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction
from launch_ros.actions import Node

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, RegisterEventHandler
from launch.conditions import IfCondition, UnlessCondition
from launch.event_handlers import OnProcessExit
from launch.substitutions import Command, FindExecutable, PathJoinSubstitution, LaunchConfiguration
from launch.launch_description_sources import PythonLaunchDescriptionSource

from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare

from nav2_common.launch import RewrittenYaml

import xacro

def launch_setup(context, *args, **kwargs):

    # Arguments
    use_sim_time = LaunchConfiguration("use_sim_time").perform(context)
    namespace = LaunchConfiguration("namespace").perform(context)
    slam_mode = LaunchConfiguration("slam_mode").perform(context)
    sync = LaunchConfiguration("sync").perform(context)
    map_file_name = LaunchConfiguration("map_file_name").perform(context)

    # Get the full absolute path of the map file
    map_file_full_path = os.path.join(get_package_share_directory('muro_slam'), 'maps', map_file_name)

    # Add the full map path and SLAM mode to the YAML
    params_file = RewrittenYaml(
        source_file=os.path.join(get_package_share_directory('muro_slam'),'config','slam.yaml'),
        param_rewrites={
            # Pass in empty string if the map_file_name wasn't specified. If it was then pass in the absolute path
            'map_file_name': "" if map_file_name == "" else map_file_full_path,
            'mode': slam_mode

        },
        convert_types=True
    ).perform(context)

    # SLAM Launch File
    slam = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(get_package_share_directory("turtlebot4_navigation"), "launch", "slam.launch.py")
        ),
        launch_arguments={
            "params": params_file,
            "use_sim_time": use_sim_time,
            "namespace": namespace,

            # use async to not overload the sim
            "sync": sync
        }.items()
    )

    return [ slam ]


ARGUMENTS = [
    DeclareLaunchArgument(
        "use_sim_time",
        default_value="false",
        description="Whether or not to use sim time. Defaults to false",
    ),
    DeclareLaunchArgument(
        "namespace", 
        default_value="",
        description='Robot namespace. Defaults to empty',
    ),
    DeclareLaunchArgument(
        "slam_mode",
        default_value="mapping",
        description="The mode to use with slam_toolbox. Defaults to mapping, other option is localization",
    ),
    DeclareLaunchArgument(
        "sync",
        default_value="true",
        description="Use Synchronous or Asynchronous model for using scans. Defaults to true for using synchronous",
    ),
    DeclareLaunchArgument(
        "map_file_name",
        default_value="",
        description="The filename of the map file to use. Defaults to empty. You don't need to add the file extension.",
    )
]


def generate_launch_description():

    nodes = [
        OpaqueFunction(function=launch_setup)
    ]

    return LaunchDescription(ARGUMENTS + nodes)
