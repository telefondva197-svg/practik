#include "task_manager.hpp"
#include <cassert>
int main() {
    TaskManager manager;
    const int id = manager.add("test", 1);
    assert(manager.list().size() == 1);
    assert(manager.complete(id));
    assert(!manager.complete(999));
    assert(manager.remove(id));
    assert(manager.list().empty());
}
