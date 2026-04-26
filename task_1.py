from queue import Queue
import uuid

q = Queue()

def generate_request():
    new_request = uuid.uuid4()
    q.put(new_request)
    print(f"заявка {str(new_request)} створена")

def process_request():
    if (not q.empty()):
        request = q.get()
        print(f"заявка {str(request)} оброблена (шляхом виводу в термінал)")
    else:
        print("черга пуста")

while (True):
    string = input("type generate, process ot exit: ")

    if (string == "generate"):
        generate_request()
    elif (string == "process"):
        process_request()
    elif (string == "exit"):
        break