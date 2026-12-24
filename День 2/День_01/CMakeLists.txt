cmake_minimum_required(VERSION 3.16)
project(taskflow_stubs CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

add_library(taskflow_stubs STATIC src/stubs.cpp)
target_include_directories(taskflow_stubs PUBLIC include)

if(MSVC)
    target_compile_options(taskflow_stubs PRIVATE /W4 /WX)
else()
    target_compile_options(taskflow_stubs PRIVATE -Wall -Wextra -Werror)
endif()