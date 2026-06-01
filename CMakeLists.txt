cmake_minimum_required(VERSION 3.23)

project(libhello
    VERSION 1.0.0
    DESCRIPTION "A sample C++ library that prints hello"
    LANGUAGES CXX)


# ---------------------------------------------------------------------------
# Dependencies
# ---------------------------------------------------------------------------
find_package(fmt REQUIRED)

# ---------------------------------------------------------------------------
# main library target
# ---------------------------------------------------------------------------
add_library(hello src/hello.cpp)

target_sources(hello
    PUBLIC
        FILE_SET hello_headers TYPE HEADERS
            BASE_DIRS ${CMAKE_CURRENT_SOURCE_DIR}/include
            FILES include/hello/hello.h)

target_link_libraries(hello PRIVATE fmt::fmt)

# ---------------------------------------------------------------------------
# Symbol visibility / dllexport handling
# ---------------------------------------------------------------------------
include(GenerateExportHeader)
generate_export_header(hello
    EXPORT_FILE_NAME ${CMAKE_CURRENT_BINARY_DIR}/include/hello/hello_export.h)

target_sources(hello
    PUBLIC
        FILE_SET hello_generated_headers TYPE HEADERS
            BASE_DIRS ${CMAKE_CURRENT_BINARY_DIR}/include
            FILES ${CMAKE_CURRENT_BINARY_DIR}/include/hello/hello_export.h)

# Hide symbols by default; only those marked HELLO_EXPORT are exported.
set_target_properties(hello PROPERTIES
    CXX_VISIBILITY_PRESET hidden
    VISIBILITY_INLINES_HIDDEN ON
    WINDOWS_EXPORT_ALL_SYMBOLS OFF)

# ---------------------------------------------------------------------------
# Install rules
# ---------------------------------------------------------------------------
include(GNUInstallDirs)

install(TARGETS hello
    EXPORT libhelloTargets
    LIBRARY   DESTINATION ${CMAKE_INSTALL_LIBDIR}
    ARCHIVE   DESTINATION ${CMAKE_INSTALL_LIBDIR}
    RUNTIME   DESTINATION ${CMAKE_INSTALL_BINDIR}
    FILE_SET hello_headers           DESTINATION ${CMAKE_INSTALL_INCLUDEDIR}
    FILE_SET hello_generated_headers DESTINATION ${CMAKE_INSTALL_INCLUDEDIR})

# ---------------------------------------------------------------------------
# Package config files
# ---------------------------------------------------------------------------
include(CMakePackageConfigHelpers)

set(LIBHELLO_INSTALL_CMAKEDIR ${CMAKE_INSTALL_LIBDIR}/cmake/libhello)

# Export set -> libhello-targets.cmake, with the libhello:: namespace.
install(EXPORT libhelloTargets
    FILE libhello-targets.cmake
    NAMESPACE libhello::
    DESTINATION ${LIBHELLO_INSTALL_CMAKEDIR})

# Generate libhello-config.cmake from the template.
configure_package_config_file(
    ${CMAKE_CURRENT_SOURCE_DIR}/cmake/libhello-config.cmake.in
    ${CMAKE_CURRENT_BINARY_DIR}/libhello-config.cmake
    INSTALL_DESTINATION ${LIBHELLO_INSTALL_CMAKEDIR})

# Generate the version file. SameMajorVersion => semantic-versioning compatible.
write_basic_package_version_file(
    ${CMAKE_CURRENT_BINARY_DIR}/libhello-config-version.cmake
    VERSION ${PROJECT_VERSION}
    COMPATIBILITY SameMajorVersion)

install(FILES
        ${CMAKE_CURRENT_BINARY_DIR}/libhello-config.cmake
        ${CMAKE_CURRENT_BINARY_DIR}/libhello-config-version.cmake
    DESTINATION ${LIBHELLO_INSTALL_CMAKEDIR})
