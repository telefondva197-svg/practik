cmake_minimum_required(VERSION 3.16)
project(TaskFlowDay10 LANGUAGES CXX)
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

add_library(taskflow_analytics src/analytics.cpp)
target_include_directories(taskflow_analytics PUBLIC include)
target_compile_options(taskflow_analytics PRIVATE -Wall -Wextra -Wpedantic)

add_executable(taskflow main.cpp)
target_link_libraries(taskflow PRIVATE taskflow_analytics)

enable_testing()
add_executable(analytics_test tests/analytics_test.cpp)
target_link_libraries(analytics_test PRIVATE taskflow_analytics)
add_test(NAME analytics_test COMMAND analytics_test)
