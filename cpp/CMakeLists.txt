cmake_minimum_required(VERSION 3.12)
project(NumericalLinearAlgebraLab CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Warnings stricts
if(MSVC)
    add_compile_options(/W4 /WX)
else()
    add_compile_options(-Wall -Wextra -Werror)
endif()

include_directories(${CMAKE_CURRENT_SOURCE_DIR}/include)

add_executable(linalg_demo
    src/linalg.cpp
    src/main.cpp
)
