#include "task_manager.hpp"
#include <chrono>
#include <iostream>
int main(){
 TaskManager m; auto start=std::chrono::high_resolution_clock::now();
 for(int i=1;i<=20000;++i)m.add_task(Task{i,"Task",i%4+1,false,{"all","group"}});
 for(int i=1;i<=10000;++i)if(!m.get_task(i)||!m.update_status(i,true))return 2;
 auto end=std::chrono::high_resolution_clock::now();
 std::cout<<"Tasks="<<m.size()<<"; operations=10000; time="<<std::chrono::duration<double,std::milli>(end-start).count()<<"ms; tag_index="<<m.find_by_tag("all").size()<<"\n";
}
