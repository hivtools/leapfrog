cmake_minimum_required(VERSION 3.19)
project(standalone_model)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(HDF5 REQUIRED COMPONENTS C CXX)
add_executable(simulate_model simulate_model.cpp)
target_link_libraries(simulate_model HDF5::HDF5)
target_include_directories(simulate_model PRIVATE ../leapfrog-core/include/)

# Keep floating-point results bit-identical to the R and C++ interfaces
# (checked by model-output-equality). With GNU extensions on, GCC allows
# fusing a*b + c into one FMA instruction, which rounds differently. On
# toolchains that target FMA hardware by default (e.g. Ubuntu 26.04's
# amd64v3 GCC) that changes outputs in the last bits.
if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
  target_compile_options(simulate_model PRIVATE -ffp-contract=off)
endif()

