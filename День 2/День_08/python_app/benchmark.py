import time, tracemalloc
from task_manager import TaskManager
def main():
    m=TaskManager(auto_save=False); tracemalloc.start(); t=time.perf_counter()
    for i in range(1,20001): m.add_task(f"Task #{i}",i%4+1,i,("all",f"g{i%10}"))
    for i in range(1,10001): m.get_task(i); m.update_status(i,True)
    m.flush(); elapsed=time.perf_counter()-t
    current,peak=tracemalloc.get_traced_memory(); tracemalloc.stop()
    print(f"Tasks=20000; lookups+updates=10000; time={elapsed:.4f}s; current={current/1024:.1f}KB; peak={peak/1024:.1f}KB; tag_index={len(m.find_by_tag('all'))}")
if __name__=="__main__": main()
