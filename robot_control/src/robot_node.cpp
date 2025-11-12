#include <cstdio>
#include "robot_gazebo/demo_lib.hpp"

int main(int argc, char ** argv)
{
  (void) argc;
  (void) argv;

  robot_gazebo::DemoLib obj;
  obj.doSomething(1);

  printf("hello world robot_control package\n");
  return 0;
}
