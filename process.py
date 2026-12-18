from collections import deque
Time_Slice=2
class process:
    def __init__(self,pid,name,program):
        self.pid=pid
        self.name=name
        self.program=program
        self.state="ready"
        self.reply=None
        self.wake_at=None
        self.waiting_for=None
        self.exit_code=None



def chatty(word,times):
    for number in range(1,times+1):
        yield("write",f"{word} {number}")
    return 0


hello=process(1,"hello",chatty("hello",2))
print(hello.pid,hello.name,hello.state)
print("______________________________")





program=chatty("hello",2)
print(program.send(None))
print(program.send(None))
try:
    program.send(None)
except StopIteration as finished:
    print("finished with exit code",finished.value)



"""
a process can be in 4 states :
*ready ; when it's in the queue for the CPU
*running ; while it's has the CPU 
*waiting ; while i can't carry on until something happens(a nap to end)
*terminated ; once it's finished

"""