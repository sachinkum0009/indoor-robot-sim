#ifndef ROBOT_GAZEBO__DEMO_LIB_HPP_
#define ROBOT_GAZEBO__DEMO_LIB_HPP_

#include "robot_gazebo/visibility_control.h"

namespace robot_gazebo
{

class DemoLib
{
public:
  DemoLib();

  virtual ~DemoLib();

  /// @brief this function does something
  /// @param a: int
  void doSomething(int a);
};

}  // namespace robot_gazebo

#endif  // ROBOT_GAZEBO__DEMO_LIB_HPP_
