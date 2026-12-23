cmake_minimum_required(VERSION 3.15...3.27)
project(${SKBUILD_PROJECT_NAME} LANGUAGES CXX)

# Try to import all Python components potentially needed by nanobind
find_package(Python 3.10
  REQUIRED COMPONENTS Interpreter Development.Module
  OPTIONAL_COMPONENTS Development.SABIModule)

# Import nanobind through CMake's find_package mechanism
find_package(nanobind CONFIG REQUIRED)

# set C++ to require 20
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

nanobind_add_module(_core MODULE src/main.cpp)
target_include_directories(_core PRIVATE ../leapfrog-core/include)

# Keep floating-point results bit-identical to the R and C++ interfaces
# (checked by model-output-equality). With GNU extensions on, GCC allows
# fusing a*b + c into one FMA instruction, which rounds differently. On
# toolchains that target FMA hardware by default (e.g. Ubuntu 26.04's
# amd64v3 GCC) that changes outputs in the last bits.
if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
  target_compile_options(_core PRIVATE -ffp-contract=off)
endif()
install(TARGETS _core DESTINATION ${SKBUILD_PROJECT_NAME})
