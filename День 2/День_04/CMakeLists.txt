cmake_minimum_required(VERSION 3.16)
project(taskflow_practice CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

add_executable(demo_errors
    src/main.cpp
    src/logger.cpp
)
target_include_directories(demo_errors PRIVATE include)