from collections import deque
from process import Process


class Kernel:
    def __init__(self):
        self.processes= {}
        self.ready=deque()
        self.tick = 0
        self.next_pid = 1

    def log(self,message):
        print(f"[tick {self.tick:2} {message}]")

    def spawn(self,name,program):
        process=Process(self.next_pid, name, program)
        self.processes[process.pid]=process
        self.ready.append(process)
        self.next_pid+=1
        return process.pid

    def ps(self):
        print("PID   STATE    NAME")
        for process in self.processes.values():
            print(f"{process.pid:<4} {process.state:11} {process.name}")


def chatty(word,time):
    for number in range(1,time+1):
        yield("write",f"{word} {number}")
    return 0
    
kernel=Kernel()
kernel.spawn("ping",chatty("ping",3))
kernel.spawn("pong",chatty("pong",3))
print("next in line:",kernel.ready[0].name)