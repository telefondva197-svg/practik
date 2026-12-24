cmake_minimum_required(VERSION 3.10)
project(InventoCPP)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

include_directories(include)

add_executable(invento
    src/main.cpp
    src/Inventory.cpp
    src/SearchModule.cpp
    src/AuditModule.cpp
    src/FileModule.cpp
)
