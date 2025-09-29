"""
Problem 1: Duplicate Tracker

You are given a collection of product IDs. Some IDs may appear more than once.
Write a function that returns True if any duplicates are found, and False otherwise.

Example:
Input: [10, 20, 30, 20, 40]
Output: True

Input: [1, 2, 3, 4, 5]
Output: False
"""

def has_duplicates(product_ids):
    return len(product_ids) != len(set(product_ids))


print(has_duplicates([10, 20, 30, 20, 40]))  
print(has_duplicates([1, 2, 3, 4, 5]))     


# A set is the most appropriate data structure here because it automatically removes duplicates.
# I compared the size of the set to the original list: if they differ, the set has removed dupilcate and thus duplicates exist.
# The runtime is O(n). This is becuase creating the set is O(n) and the len() opperations are O(1)



"""
Problem 2: Order Manager

You need to maintain a list of tasks in the order they were added, and support removing tasks from the front.
Implement a class that supports add_task(task) and remove_oldest_task().

Example:
task_queue = TaskQueue()
task_queue.add_task("Email follow-up")
task_queue.add_task("Code review")
task_queue.remove_oldest_task() → "Email follow-up"
"""

class TaskQueue:
    def __init__(self):
        # Your initialization here
        self.queue = []

    def add_task(self, task):
        self.queue.append(task)


    def remove_oldest_task(self):
        if self.queue:
            return self.queue.pop(0)
        else:
         return None
     

# I used a list to simulate a queue because tasks need to be processed in the order they arrive (FIFO).
# append() adds to the end O(1), and pop(0) removes from the front which is O(n) becuase the items shift.
# For small task queues this is acceptable, though deque would be more efficient for large-scale use.

task_queue = TaskQueue()
task_queue.add_task("Email follow-up")
task_queue.add_task("Code review")

print(task_queue.remove_oldest_task())  
print(task_queue.remove_oldest_task())  
print(task_queue.remove_oldest_task()) 

"""
Problem 3: Unique Value Counter

You receive a stream of integer values. At any point, you should be able to return the number of unique values seen so far.

Example:
tracker = UniqueTracker()
tracker.add(10)
tracker.add(20)
tracker.add(10)
tracker.get_unique_count() → 2
"""

class UniqueTracker:
    def __init__(self):
        self.set = set()

    def add(self, value):
        self.set.add(value)

    def get_unique_count(self):
        return len(self.set)

tracker = UniqueTracker()
tracker.add(10)
tracker.add(20)
tracker.add(10)

print(tracker.get_unique_count())            
            
# A set was the best choice because it only stores unique values, so duplicates were ignored automatically.
# add() operations are O(1) on average, and checking the unique count with len() is also O(1).
# This makes the tracker efficient even for long streams of data.
