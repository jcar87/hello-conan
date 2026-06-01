import os

from conan import ConanFile
from conan.tools.cmake import CMake, CMakeToolchain, CMakeDeps, cmake_layout
from conan.tools.files import rmdir


class LibhelloConan(ConanFile):
    name = "libhello"
    version = "1.0.0"
    description = "A sample C++ library that prints hello"
    license = "MIT"
    url = "https://github.com/conan-io/hello-conan"
    homepage = "https://github.com/conan-io/hello-conan"
    topics = ("sample", "hello", "cmake")
    settings = "os", "compiler", "build_type", "arch"
    options = {
        "shared": [True, False],
        "fPIC": [True, False],
    }
    default_options = {
        "shared": False,
        "fPIC": True,
    }

    implements = ["auto_shared_fpic"]

    # Sources are exported alongside the recipe.
    exports_sources = "CMakeLists.txt", "src/*", "include/*", "cmake/*"

    def requirements(self):
        self.requires("fmt/[>=10]")

    def layout(self):
        cmake_layout(self)

    def generate(self):
        deps = CMakeDeps(self)
        deps.generate()
        tc = CMakeToolchain(self)
        tc.generate()

    def build(self):
        cmake = CMake(self)
        cmake.configure()
        cmake.build()

    def package(self):
        cmake = CMake(self)
        cmake.install()
        rmdir(self, os.path.join(self.package_folder, "lib", "cmake"))

    def package_info(self):
        self.cpp_info.libs = ["hello"]
        self.cpp_info.set_property("cmake_file_name", "libhello")
        self.cpp_info.set_property("cmake_target_name", "libhello::hello")
