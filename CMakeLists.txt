# CMakeList.txt : CMake project for Day_31, include source and define
# project specific logic here.
#
cmake_minimum_required (VERSION 3.8)

# Enable Hot Reload for MSVC compilers if supported.
if (POLICY CMP0141)
  cmake_policy(SET CMP0141 NEW)
  set(CMAKE_MSVC_DEBUG_INFORMATION_FORMAT "$<IF:$<AND:$<C_COMPILER_ID:MSVC>,$<CXX_COMPILER_ID:MSVC>>,$<$<CONFIG:Debug,RelWithDebInfo>:EditAndContinue>,$<$<CONFIG:Debug,RelWithDebInfo>:ProgramDatabase>>")
endif()

project ("Day_31")

# Add source to this project's executable.
add_executable (Day_31 "Day_31.cpp" "Day_31.h")

if (CMAKE_VERSION VERSION_GREATER 3.12)
  set_property(TARGET Day_31 PROPERTY CXX_STANDARD 20)
endif()

# TODO: Add tests and install targets if needed.
