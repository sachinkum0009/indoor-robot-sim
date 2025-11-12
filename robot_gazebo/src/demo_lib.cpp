#include <iostream>
#include "robot_gazebo/demo_lib.hpp"

namespace robot_gazebo
{

DemoLib::DemoLib()
{
}

DemoLib::~DemoLib()
{
}

void DemoLib::doSomething(int a)
{
    printf("value of a: %d", a);
}

}  // namespace robot_gazebo
