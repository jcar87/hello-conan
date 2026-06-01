cmake_minimum_required(VERSION 3.15)

project(libhello_test LANGUAGES CXX)

find_package(libhello REQUIRED)

add_executable(example src/example.cpp)
target_link_libraries(example PRIVATE libhello::hello)
