#include "hello/hello.h"

#include <fmt/core.h>

namespace hello {

void print_hello() {
    fmt::print("Hello from libhello!\n");
}

}  // namespace hello
