cmake_minimum_required(VERSION 3.16)
project(PacketAnalyzer VERSION 1.0)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)


set(SOURCES
    src/main.cpp
    src/pcap_reader.cpp
    src/packet_parser.cpp
)


include_directories(${CMAKE_SOURCE_DIR}/include)


add_executable(packet_analyzer ${SOURCES})

if(APPLE)
    # Add any macOS-specific settings here
endif()
