# Notice of origin

Code based on Hiwonder MentorPi (https://github.com/Hiwonder/MentorPi, commit fb6d9969). Included with Hiwonder's
permission, confirmed by the author of the repository. The original code declares no licence; the changes of the
Robotek team are under MIT.

Changes of the team compared with MentorPi (`driver/ros_robot_controller_msgs`): the package is called `rrc_lite_msgs`
and has one more message, `SetAckerServoState` (`float64 duration`, `uint16 position` in microseconds).
